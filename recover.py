import sys

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# 46 MB file, we can easily find the first occurrence of `function flattenEffects(`
idx_flatten = content.find("  function flattenEffects(")
idx_resolve = content.find("  function resolveTurn(")

print(f"flatten: {idx_flatten}, resolve: {idx_resolve}")

idx_api = content.rfind("  // ── 暴露 API")
print(f"API: {idx_api}")

# find the last '})();'
idx_end = content.rfind("})();")
print(f"end: {idx_end}")

# Can we reconstruct?
if idx_flatten != -1 and idx_resolve != -1 and idx_api != -1 and idx_end != -1:
    # Notice that the huge garbage might be duplicated everywhere.
    # What if we just take everything before idx_flatten, then new_flatten, then the last block?
    # Wait, the last block must contain resolveTurn all the way to idx_end!
    # Does the last block contain resolveTurn cleanly?
    
    # find the LAST occurrence of resolveTurn before idx_api
    idx_resolve_last = content.rfind("  function resolveTurn(", 0, idx_api)
    print(f"last resolve: {idx_resolve_last}")
    
    if idx_flatten < idx_resolve_last:
        prefix = content[:idx_flatten]
        
        new_flatten = """  function flattenEffects(effects, activeFighter, sideState) {
    const flat = [];
    for (const e of effects) {
      if (e.type === 'IF_FORM') {
        const isBear = activeFighter.isTransformed;
        if ((e.form === 'BEAR' && isBear) || (e.form === 'HUMAN' && !isBear)) {
          flat.push(...flattenEffects(e.effects, activeFighter, sideState));
        }
      } else if (e.type === 'SHIPS') {
        if (activeFighter.id === 'CHING') {
          activeFighter.ships = Math.min(20, (activeFighter.ships || 0) + e.amount);
          log(`⛵ ${activeFighter.shortName} 艦隊增加 ${e.amount}，現有 ${activeFighter.ships} 船艦`, 'special');
        }
        flat.push(e);
      } else if (e.type === 'RESET_SHIPS') {
        if (activeFighter.id === 'CHING') {
          activeFighter.ships = 0;
          log(`⛵ ${activeFighter.shortName} 艦隊重置為 0`, 'special');
        }
        flat.push(e);
      } else if (e.type === 'IF_SHIPS_RANGE') {
        const ships = activeFighter.ships !== undefined ? activeFighter.ships : 0;
        if (ships >= e.min && ships <= e.max) {
          flat.push(...flattenEffects(e.effects, activeFighter, sideState));
        }
      } else if (e.type === 'IF_SHIPS_EXACT') {
        const ships = activeFighter.ships !== undefined ? activeFighter.ships : 0;
        if (ships === e.amount) {
          flat.push(...flattenEffects(e.effects, activeFighter, sideState));
        }
      } else {
        flat.push(e);
      }
    }
    return flat;
  }

"""
        
        suffix = content[idx_resolve_last:idx_end + 5]
        
        # Remove step 17
        step17_idx = suffix.find("      // 17. 艦隊軌跡")
        step18_idx = suffix.find("      // 18. 神諭軌跡")
        if step17_idx != -1 and step18_idx != -1:
            suffix = suffix[:step17_idx] + suffix[step18_idx:]
            
        final_content = prefix + new_flatten + suffix
        with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
            f.write(final_content)
        print(f"Recovered file size: {len(final_content)} bytes")
