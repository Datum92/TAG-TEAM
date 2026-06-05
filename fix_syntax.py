import re

with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

fixes = [
    ("if (cActive.hasGolemPresence) log(`🛡️ CPU ${cActive.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); cActive.hasGolemPresence=false; cPartner.hasGolemPresence=true;",
     "if (cActive.hasGolemPresence) { log(`🛡️ CPU ${cActive.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); cActive.hasGolemPresence=false; cPartner.hasGolemPresence=true; }"),
     
    ("if (cPartner.hasGolemPresence) log(`🛡️ CPU ${cPartner.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); cPartner.hasGolemPresence=false; cActive.hasGolemPresence=true;",
     "if (cPartner.hasGolemPresence) { log(`🛡️ CPU ${cPartner.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); cPartner.hasGolemPresence=false; cActive.hasGolemPresence=true; }"),
     
    ("if (pActive.hasGolemPresence) log(`🛡️ 玩家 ${pActive.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); pActive.hasGolemPresence=false; pPartner.hasGolemPresence=true;",
     "if (pActive.hasGolemPresence) { log(`🛡️ 玩家 ${pActive.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); pActive.hasGolemPresence=false; pPartner.hasGolemPresence=true; }"),
     
    ("if (pPartner.hasGolemPresence) log(`🛡️ 玩家 ${pPartner.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); pPartner.hasGolemPresence=false; pActive.hasGolemPresence=true;",
     "if (pPartner.hasGolemPresence) { log(`🛡️ 玩家 ${pPartner.shortName} 受魔像守護保護，免疫攻擊！並交還標記。`, 'special'); pPartner.hasGolemPresence=false; pActive.hasGolemPresence=true; }")
]

for old, new in fixes:
    content = content.replace(old, new)

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("Syntax error fixed in gameEngine.js")
