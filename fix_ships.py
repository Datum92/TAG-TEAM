import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Refactor flattenEffects
flatten_pattern = re.compile(
    r"  function flattenEffects\(effects, activeFighter, sideState\) \{\n"
    r"    const flat = \[\];\n"
    r"    for \(const e of effects\) \{\n"
    r"      if \(e\.type === 'IF_FORM'\) \{\n"
    r"        const isBear = activeFighter\.isTransformed;\n"
    r"        if \(\(e\.form === 'BEAR' && isBear\) || \(e\.form === 'HUMAN' && !isBear\)\) \{\n"
    r"          flat\.push\(\.\.\.flattenEffects\(e\.effects, activeFighter, sideState\)\);\n"
    r"        \}\n"
    r"      \} else if \(e\.type === 'IF_SHIPS_RANGE'\) \{\n"
    r"        const ships = activeFighter\.ships !== undefined \? activeFighter\.ships : 0;\n"
    r"        if \(ships >= e\.min && ships <= e\.max\) \{\n"
    r"          flat\.push\(\.\.\.flattenEffects\(e\.effects, activeFighter, sideState\)\);\n"
    r"        \}\n"
    r"      \} else if \(e\.type === 'IF_SHIPS_EXACT'\) \{\n"
    r"        const ships = activeFighter\.ships !== undefined \? activeFighter\.ships : 0;\n"
    r"        if \(ships === e\.amount\) \{\n"
    r"          flat\.push\(\.\.\.flattenEffects\(e\.effects, activeFighter, sideState\)\);\n"
    r"        \}\n"
    r"      \} else \{\n"
    r"        flat\.push\(e\);\n"
    r"      \}\n"
    r"    \}\n"
    r"    return flat;\n"
    r"  \}", re.MULTILINE
)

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
  }"""

content = flatten_pattern.sub(new_flatten, content)

# Remove step 17
step17_pattern = re.compile(
    r"      // 17\. 艦隊軌跡（SHIPS / RESET_SHIPS）\n"
    r"      for \(const e of pEffectsActive\.filter\(ef => ef\.type === 'SHIPS'\)\) \{\n"
    r"        const ching = p\.fighters\.find\(f => f\.id === 'CHING'\);\n"
    r"        if \(ching\) \{\n"
    r"          ching\.ships = Math\.min\(20, ching\.ships \+ e\.amount\);\n"
    r"          log\(`🌟 \$\{ching\.shortName\} 艦隊增加 \$\{e\.amount\}，現有 \$\{ching\.ships\} 船艦`, 'special'\);\n"
    r"        \}\n"
    r"      \}\n"
    r"      for \(const e of pEffectsActive\.filter\(ef => ef\.type === 'RESET_SHIPS'\)\) \{\n"
    r"        const ching = p\.fighters\.find\(f => f\.id === 'CHING'\);\n"
    r"        if \(ching\) \{ ching\.ships = 0; log\(`🌟 艦隊重置為 0`, 'special'\); \}\n"
    r"      \}\n"
    r"      for \(const e of cEffectsActive\.filter\(ef => ef\.type === 'SHIPS'\)\) \{\n"
    r"        const ching = c\.fighters\.find\(f => f\.id === 'CHING'\);\n"
    r"        if \(ching\) \{\n"
    r"          ching\.ships = Math\.min\(20, ching\.ships \+ e\.amount\);\n"
    r"          log\(`🌟 \$\{ching\.shortName\} 艦隊增加 \$\{e\.amount\}，現有 \$\{ching\.ships\} 船艦`, 'special'\);\n"
    r"        \}\n"
    r"      \}\n"
    r"      for \(const e of cEffectsActive\.filter\(ef => ef\.type === 'RESET_SHIPS'\)\) \{\n"
    r"        const ching = c\.fighters\.find\(f => f\.id === 'CHING'\);\n"
    r"        if \(ching\) \{ ching\.ships = 0; \}\n"
    r"      \}\n",
    re.MULTILINE
)

new_content = step17_pattern.sub("", content)

if content == new_content:
    print("WARNING: Step 17 not removed! Maybe pattern didn't match.")
    
with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Updated gameEngine.js with sequential SHIPS handling.")
