import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Fix Golem Protection Logic
# In resolveTurn, around line 1032
golem_protect_p_active = """            if (tgtActive) {
              if (cActive.hasGolemPresence) {
                log(`🛡️ CPU ${cActive.shortName} 受魔像守護標記保護，免疫攻擊！`, 'special');
              } else {
                dmgObj[`${oppPrefix}Active`] += amt;
                log(`💥 ${e.type === 'ATTACK' ? active.shortName : partner.shortName} 觸發額外攻擊！對 ${myOppActive.shortName} 造成 ${amt} 傷害`, 'attack');
              }
            } else if (tgtPartner || e.target === 'OPP_PARTNER') {
              if (cPartner.hasGolemPresence) {
                log(`🛡️ CPU ${cPartner.shortName} 受魔像守護標記保護，免疫攻擊！`, 'special');
              } else {
                dmgObj[`${oppPrefix}Partner`] += amt;
                log(`💥 ${e.type === 'ATTACK' ? active.shortName : partner.shortName} 觸發額外攻擊！對 ${myOppPartner.shortName} 造成 ${amt} 傷害`, 'attack');
              }
            } else if (e.target === 'OPP_BOTH') {
              if (cActive.hasGolemPresence) {
                log(`🛡️ CPU ${cActive.shortName} 受魔像守護標記保護，免疫攻擊！`, 'special');
              } else {
                dmgObj[`${oppPrefix}Active`] += amt;
              }
              if (cPartner.hasGolemPresence) {
                log(`🛡️ CPU ${cPartner.shortName} 受魔像守護標記保護，免疫攻擊！`, 'special');
              } else {
                dmgObj[`${oppPrefix}Partner`] += amt;
              }
              log(`💥 ${e.type === 'ATTACK' ? active.shortName : partner.shortName} 觸發額外攻擊！對雙方造成 ${amt} 傷害`, 'attack');
            }"""

# Wait, instead of replacing every single attack line, let's replace the dmg application logic for ATTACK and PARTNER_ATTACK
# Around line 1045
pattern_attack = re.compile(r"""            if \(tgtActive\) \{\s*dmgObj\[`\$\{oppPrefix\}Active`\] \+= amt;\s*log\(`[^`]+`, 'attack'\);\s*\} else if \(tgtPartner \|\| e\.target === 'OPP_PARTNER'\) \{\s*dmgObj\[`\$\{oppPrefix\}Partner`\] \+= amt;\s*log\(`[^`]+`, 'attack'\);\s*\} else if \(e\.target === 'OPP_BOTH'\) \{\s*dmgObj\[`\$\{oppPrefix\}Active`\] \+= amt;\s*dmgObj\[`\$\{oppPrefix\}Partner`\] \+= amt;\s*log\(`[^`]+`, 'attack'\);\s*\}""")

new_attack = """            if (tgtActive) {
              if (myOppActive.hasGolemPresence) {
                log(`🛡️ ${myOppActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
              } else {
                dmgObj[`${oppPrefix}Active`] += amt;
                log(`💥 ${e.type === 'ATTACK' ? active.shortName : partner.shortName} 攻擊！對 ${myOppActive.shortName} 造成 ${amt} 傷害`, 'attack');
              }
            } else if (tgtPartner || e.target === 'OPP_PARTNER') {
              if (myOppPartner.hasGolemPresence) {
                log(`🛡️ ${myOppPartner.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
              } else {
                dmgObj[`${oppPrefix}Partner`] += amt;
                log(`💥 ${e.type === 'ATTACK' ? active.shortName : partner.shortName} 攻擊！對 ${myOppPartner.shortName} 造成 ${amt} 傷害`, 'attack');
              }
            } else if (e.target === 'OPP_BOTH') {
              if (myOppActive.hasGolemPresence) {
                log(`🛡️ ${myOppActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
              } else {
                dmgObj[`${oppPrefix}Active`] += amt;
              }
              if (myOppPartner.hasGolemPresence) {
                log(`🛡️ ${myOppPartner.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
              } else {
                dmgObj[`${oppPrefix}Partner`] += amt;
              }
              log(`💥 ${e.type === 'ATTACK' ? active.shortName : partner.shortName} 攻擊了雙方！(每體 ${amt} 傷害)`, 'attack');
            }"""

content = pattern_attack.sub(new_attack, content)

# Also fix the initial attack damage around line 230
pattern_initial_attack_p = re.compile(r"""          if \(tgtActive\) \{\s*dmg\.cActive \+= amt;\s*log\(`[^`]+`, 'attack'\);\s*\} else if \(tgtPartner \|\| e\.target === 'OPP_PARTNER'\) \{\s*dmg\.cPartner \+= amt;\s*log\(`[^`]+`, 'attack'\);\s*\} else if \(e\.target === 'OPP_BOTH'\) \{\s*dmg\.cActive \+= amt;\s*dmg\.cPartner \+= amt;\s*log\(`[^`]+`, 'attack'\);\s*\}""")
new_initial_attack_p = """          if (tgtActive) {
            if (cActive.hasGolemPresence) log(`🛡️ CPU ${cActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
            else { dmg.cActive += amt; log(`💥 ${e.type === 'ATTACK' ? pActive.shortName : pPartner.shortName} 攻擊！造成 ${amt} 傷害`, 'attack'); }
          } else if (tgtPartner || e.target === 'OPP_PARTNER') {
            if (cPartner.hasGolemPresence) log(`🛡️ CPU ${cPartner.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
            else { dmg.cPartner += amt; log(`💥 ${e.type === 'ATTACK' ? pActive.shortName : pPartner.shortName} 攻擊夥伴！造成 ${amt} 傷害`, 'attack'); }
          } else if (e.target === 'OPP_BOTH') {
            if (cActive.hasGolemPresence) log(`🛡️ CPU ${cActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
            else dmg.cActive += amt;
            if (cPartner.hasGolemPresence) log(`🛡️ CPU ${cPartner.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
            else dmg.cPartner += amt;
            log(`💥 ${e.type === 'ATTACK' ? pActive.shortName : pPartner.shortName} 攻擊雙方！造成 ${amt} 傷害`, 'attack');
          }"""
content = pattern_initial_attack_p.sub(new_initial_attack_p, content)

pattern_initial_attack_c = re.compile(r"""          if \(tgtActive\) \{\s*dmg\.pActive \+= amt;\s*log\(`[^`]+`, 'attack'\);\s*\} else if \(tgtPartner \|\| e\.target === 'OPP_PARTNER'\) \{\s*dmg\.pPartner \+= amt;\s*log\(`[^`]+`, 'attack'\);\s*\} else if \(e\.target === 'OPP_BOTH'\) \{\s*dmg\.pActive \+= amt;\s*dmg\.pPartner \+= amt;\s*log\(`[^`]+`, 'attack'\);\s*\}""")
new_initial_attack_c = """          if (tgtActive) {
            if (pActive.hasGolemPresence) log(`🛡️ 玩家 ${pActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
            else { dmg.pActive += amt; log(`💥 CPU ${e.type === 'ATTACK' ? cActive.shortName : cPartner.shortName} 攻擊！造成 ${amt} 傷害`, 'attack'); }
          } else if (tgtPartner || e.target === 'OPP_PARTNER') {
            if (pPartner.hasGolemPresence) log(`🛡️ 玩家 ${pPartner.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
            else { dmg.pPartner += amt; log(`💥 CPU ${e.type === 'ATTACK' ? cActive.shortName : cPartner.shortName} 攻擊夥伴！造成 ${amt} 傷害`, 'attack'); }
          } else if (e.target === 'OPP_BOTH') {
            if (pActive.hasGolemPresence) log(`🛡️ 玩家 ${pActive.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
            else dmg.pActive += amt;
            if (pPartner.hasGolemPresence) log(`🛡️ 玩家 ${pPartner.shortName} 受魔像守護保護，免疫攻擊！`, 'special');
            else dmg.pPartner += amt;
            log(`💥 CPU ${e.type === 'ATTACK' ? cActive.shortName : cPartner.shortName} 攻擊雙方！造成 ${amt} 傷害`, 'attack');
          }"""
content = pattern_initial_attack_c.sub(new_initial_attack_c, content)

# 2. Fey Folk KO logic in doResolveTurn returning object
ko_pattern = re.compile(r"""    state\.player\.fighters\.forEach\(f => f\.isKO = f\.hp <= 0\);\s*state\.cpu\.fighters\.forEach\(f => f\.isKO = f\.hp <= 0\);\s*const pAnyKO = state\.player\.fighters\.some\(f => f\.hp <= 0\);\s*const cAnyKO = state\.cpu\.fighters\.some\(f => f\.hp <= 0\);\s*// 處理引起了 KO 的情況\(不分平手\)""")

new_ko = """    let pLoses = false;
    let cLoses = false;
    let feyRespawn = null; // 'PLAYER', 'CPU', 'BOTH'

    state.player.fighters.forEach(f => {
      if (f.hp <= 0) {
        if (!f.isKO) {
          f.isKO = true;
          log(`💀 玩家 ${f.shortName} 倒下了！`, 'special');
          if (f.id === 'FEY') {
            state.player.feySpirits++;
            log(`🧚 妖精族靈魂軌道推進至 ${state.player.feySpirits}/4`, 'special');
            if (state.player.feySpirits > 4) {
              pLoses = true;
            } else {
              feyRespawn = 'PLAYER';
            }
          } else {
            pLoses = true;
          }
        }
      }
    });

    state.cpu.fighters.forEach(f => {
      if (f.hp <= 0) {
        if (!f.isKO) {
          f.isKO = true;
          log(`💀 CPU ${f.shortName} 倒下了！`, 'special');
          if (f.id === 'FEY') {
            state.cpu.feySpirits++;
            log(`🧚 CPU 妖精族靈魂軌道推進至 ${state.cpu.feySpirits}/4`, 'special');
            if (state.cpu.feySpirits > 4) {
              cLoses = true;
            } else {
              if (feyRespawn === 'PLAYER') feyRespawn = 'BOTH';
              else feyRespawn = 'CPU';
            }
          } else {
            cLoses = true;
          }
        }
      }
    });

    const pAnyKO = pLoses;
    const cAnyKO = cLoses;

    if (feyRespawn) {
      // 妖精族需要選擇下一個上場的角色，遊戲暫停
      return { done: false, feyRespawn: feyRespawn };
    }

    // 處理引起了 KO 的情況(不分平手)"""

content = ko_pattern.sub(new_ko, content)

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("gameEngine.js updated with Fey Folk KO logic and Golem protection.")
