# Tag Team 四名鬥士卡牌與鬥士板資料庫

Google Antigravity 使用版｜妖精族、魔像、荒野幫、梅菲斯托

整理說明：本文件依使用者提供之卡牌 PDF、鬥士板 PDF、Fight Rules、Fighters’ Guide 與繁中用語手冊整理。卡牌若同名且部分副本為起始卡，會拆成「起始卡 1 張」與「非起始卡副本」兩列，方便程式辨識。

## 卡牌數量檢核

| 鬥士 | 資料列數 | 卡牌出現次數合計 | 起始卡 | 鬥士板起始生命值 | 鬥士板起始力量值 |
| --- | --- | --- | --- | --- | --- |
| 妖精族，森林之民<br>The Fey Folk, The People of the Forest | 7 | 10 | 傳奇終將逝去 | 無單一固定值；起始時選 1 位角色。三條角色生命軌分別為 3 / 4 / 5 格。 | 0 |
| 魔像，巨像守護者<br>The Golem, The Colossal Protector | 6 | 10 | 保護無辜者 | 25 | 1 |
| 荒野幫，亡命之徒<br>The Wild Bunch, The Band of Outlaws | 7 | 10 | 腐敗執法者 | 5 | 1（鬥士板另顯示夥伴於設置時獲得 1 力量） |
| 梅菲斯托，黑暗代理人<br>Mephisto, The Agent of Darkness | 7 | 10 | 雙蛇 | 13 | 1 |

## 行動圖示文字化標籤

| 標籤 | 意義 |
| --- | --- |
| [攻擊] | Attack，依攻擊者於本回合開始時的力量造成 HP 損失。 |
| [格擋] | Block，取消攻擊，但不取消直接傷害。 |
| [治療 X HP] | Heal，治療指定 HP。 |
| [力量 +X] | 獲得力量。 |
| [直接傷害 X] | Direct Damage，不是攻擊，不能被格擋。 |
| [成功] | Success，條件成功時觸發後續獎勵行動。 |
| [取消] | Cancel，取消對手卡牌。 |
| [夥伴] | Partner，指定同隊另一名鬥士。 |
| [對手的夥伴] | Opponent’s Partner，指定對方非主動鬥士。 |
| [轉移] | Transfer，將力量或標記從一名鬥士移交給另一名鬥士。 |
| [即時獎勵] | 卡牌加入戰鬥牌庫時公開並立即套用的獎勵。 |
| [召喚翻面] | 妖精族召喚卡成功格擋後翻面；新效果於下次打出該卡時才生效。 |
| [蛇標記] | 梅菲斯托的雙面蛇標記，卡牌效果依黑蛇／白蛇可見面判定。 |
| [魔像守護標記] | 魔像專屬標記，用於保護夥伴免受成功攻擊的 HP 損失。 |
| [警長標記] | 荒野幫專屬標記，會在雙方隊伍間轉移並改變部分卡牌效果。 |

## 鬥士板資料表

| 編號 | 鬥士名稱 | 起始生命值 | 起始力量值 | 生命值特殊效果 |
| --- | --- | --- | --- | --- |
| BOARD-01 | 妖精族，森林之民<br>The Fey Folk, The People of the Forest | 無單一固定值；起始時選 1 位角色。三條角色生命軌分別為 3 / 4 / 5 格。 | 0 | 精魂軌第 1～4 格：記錄目前精魂數。角色生命軌沒有 KO 格，生命耗盡時移到精魂空間並成為精魂；回合結束時推進精魂軌、選擇下一位角色，並將其生命標記放到起始格。起始格：套用該格力量效果。左側角色第 3 格：夥伴獲得 1 力量；中間角色第 4 格：夥伴獲得 1 力量；右側角色第 5 格：自己獲得 1 力量。若本回合開始時全員都是精魂，翻出《傳奇終將逝去》才會被擊倒。 |
| BOARD-02 | 魔像，巨像守護者<br>The Golem, The Colossal Protector | 25 | 1 | 第 20、15、10 格：獲得 1 力量。魔像守護標記：若夥伴板上有此標記且受到成功攻擊，夥伴不失去 HP，魔像收回標記；此標記不防護直接傷害或其他 HP 損失。 |
| BOARD-03 | 荒野幫，亡命之徒<br>The Wild Bunch, The Band of Outlaws | 5 | 1（鬥士板另顯示夥伴於設置時獲得 1 力量） | 第 5、4、3、2、1 格皆為停止格。生命標記不論因攻擊、直接傷害或治療而移動，進入停止格便立即停止；因此荒野幫每次生命變動最多只移動 1 格。若同時失去 HP 與治療，淨損失則下移 1 格，淨治療則上移 1 格。 |
| BOARD-04 | 梅菲斯托，黑暗代理人<br>Mephisto, The Agent of Darkness | 13 | 1 | 第 8 格：立即將蛇標記翻到另一面，但不套用任一面的效果。蛇標記於設置時拋擲／隨機決定朝上面；卡牌效果必須依當前朝上的蛇面判定。 |

## 卡牌資料表

### 妖精族，森林之民 / The Fey Folk, The People of the Forest

鬥士摘要：三條角色生命軌與精魂軌。起始時選擇一位角色，將生命標記放到該角色的起始格並套用該格效果；妖精族沒有一般 KO 格，角色生命耗盡時成為精魂。

| 編號 | 鬥士名稱 | 卡牌名稱 | 是否為起始卡 | 卡牌出現次數 | 即時獎勵 | 行動圖示與文字說明 |
| --- | --- | --- | --- | --- | --- | --- |
| FEY-01 | 妖精族，森林之民<br>The Fey Folk, The People of the Forest | 傳奇終將逝去<br>All Legends Must Pass | 是 | 1 | 無 | 圖示：[4 精魂] => [KO]<br>說明：若本回合開始時妖精族全員都是精魂，妖精族被擊倒。<br>EN：If all the Fey Folk are SPIRITS at the start of this turn, they are KO. |
| FEY-02 | 妖精族，森林之民<br>The Fey Folk, The People of the Forest | 糾纏<br>Entanglement | 否 | 2 | 無 | 圖示：[取消]<br>說明：取消你的對手的卡牌。<br>EN：Cancel your Opponent's card. |
| FEY-03 | 妖精族，森林之民<br>The Fey Folk, The People of the Forest | 召喚：紅帽<br>Summoning: Redcap | 否 | 1 | 無 | 圖示：[格擋]；[成功] => [召喚翻面]<br>說明：格擋你的對手的攻擊。成功：此卡在本場戰鬥剩餘時間翻面。翻面後效果：你和你的夥伴攻擊。<br>EN：Block your Opponents' attacks. Success: Turn this card upside down for the rest of the Fight. Upside-down effect: You and your Partner Attack. |
| FEY-04 | 妖精族，森林之民<br>The Fey Folk, The People of the Forest | 妖精環<br>Fairy Ring | 否 | 2 | 無 | 圖示：[夥伴 治療 2 HP × 精魂數]<br>說明：你的夥伴每有 1 個精魂就治療 2 HP。<br>EN：Your Partner Heals 2 HP per Spirit. |
| FEY-05 | 妖精族，森林之民<br>The Fey Folk, The People of the Forest | 召喚：列希<br>Summoning: Leshi | 否 | 1 | 無 | 圖示：[格擋]；[成功] => [召喚翻面]<br>說明：格擋你的對手的攻擊。成功：此卡在本場戰鬥剩餘時間翻面。翻面後效果：你和你的夥伴各獲得 1 力量。<br>EN：Block your Opponents' attacks. Success: Turn this card upside down for the rest of the Fight. Upside-down effect: You and your Partner gain 1 Power. |
| FEY-06 | 妖精族，森林之民<br>The Fey Folk, The People of the Forest | 精魂風暴<br>Spirit Storm | 否 | 2 | 無 | 圖示：[攻擊]；[攻擊力量 + 精魂數]<br>說明：攻擊。此攻擊的力量每有 1 個精魂便增加 1。<br>EN：Attack. Your Attack's Power is increased by 1 per Spirit. |
| FEY-07 | 妖精族，森林之民<br>The Fey Folk, The People of the Forest | 召喚：綠人<br>Summoning: The Green Man | 否 | 1 | 無 | 圖示：[格擋]；[成功] => [召喚翻面]<br>說明：格擋你的對手的攻擊。成功：此卡在本場戰鬥剩餘時間翻面。翻面後效果：你和你的夥伴各治療 3 HP。<br>EN：Block your Opponents' attacks. Success: Turn this card upside down for the rest of the Fight. Upside-down effect: You and your Partner Heal 3 HP. |

數量檢核：7 筆資料列，出現次數合計 10 張。

### 魔像，巨像守護者 / The Golem, The Colossal Protector

鬥士摘要：使用魔像守護標記保護夥伴；生命軌上有多個力量 +1 圖示。

| 編號 | 鬥士名稱 | 卡牌名稱 | 是否為起始卡 | 卡牌出現次數 | 即時獎勵 | 行動圖示與文字說明 |
| --- | --- | --- | --- | --- | --- | --- |
| GOL-01 | 魔像，巨像守護者<br>The Golem, The Colossal Protector | 保護無辜者<br>Protect the Innocent | 是 | 1 | 無 | 圖示：[魔像守護標記 => 夥伴]；[自身 直接傷害 3]；若夥伴已有標記 => [攻擊]<br>說明：將魔像守護標記交給你的夥伴，並受到 3 點直接傷害。若夥伴已經有該標記，改為攻擊。<br>EN：Give the Golem token to your Partner and take 3 Direct Damage. If they already have it, Attack instead. |
| GOL-02 | 魔像，巨像守護者<br>The Golem, The Colossal Protector | 保護無辜者<br>Protect the Innocent | 否 | 1 | 無 | 圖示：[魔像守護標記 => 夥伴]；[自身 直接傷害 3]；若夥伴已有標記 => [攻擊]<br>說明：將魔像守護標記交給你的夥伴，並受到 3 點直接傷害。若夥伴已經有該標記，改為攻擊。<br>EN：Give the Golem token to your Partner and take 3 Direct Damage. If they already have it, Attack instead. |
| GOL-03 | 魔像，巨像守護者<br>The Golem, The Colossal Protector | 再活化<br>Reanimation | 否 | 1 | 無 | 圖示：[下一張卡 ×2]<br>說明：在你的下一個回合，將該次翻出的卡牌效果套用兩次。<br>EN：Apply the effects of the card drawn on your next turn twice. |
| GOL-04 | 魔像，巨像守護者<br>The Golem, The Colossal Protector | 治癒傷者<br>Heal the Wounded | 否 | 2 | 加入戰鬥牌庫後，公開宣布，魔像治療 3 HP。 | 圖示：[夥伴 治療 1 HP]<br>說明：你的夥伴治療 1 HP。<br>EN：Your Partner Heals 1 HP. |
| GOL-05 | 魔像，巨像守護者<br>The Golem, The Colossal Protector | 黏土之拳<br>Fist of Clay | 否 | 3 | 無 | 圖示：[攻擊]<br>說明：攻擊。<br>EN：Attack. |
| GOL-06 | 魔像，巨像守護者<br>The Golem, The Colossal Protector | 自我犧牲<br>Self Sacrifice | 否 | 2 | 無 | 圖示：[自身 力量 -1] => [夥伴 力量 +1]<br>說明：轉移 1 力量給你的夥伴。<br>EN：Transfer 1 Power to your Partner. |

數量檢核：6 筆資料列，出現次數合計 10 張。

### 荒野幫，亡命之徒 / The Wild Bunch, The Band of Outlaws

鬥士摘要：警長標記會在雙方之間轉移；生命軌每一格都是停止格。

| 編號 | 鬥士名稱 | 卡牌名稱 | 是否為起始卡 | 卡牌出現次數 | 即時獎勵 | 行動圖示與文字說明 |
| --- | --- | --- | --- | --- | --- | --- |
| WIL-01 | 荒野幫，亡命之徒<br>The Wild Bunch, The Band of Outlaws | 腐敗執法者<br>Corrupted Lawman | 是 | 1 | 無 | 圖示：[若你有警長標記] => [交給對手] + [攻擊]；[若對手有警長標記] => [對手 力量 +1] + [收回警長標記] + [力量 +1]<br>說明：若你有警長標記，將其交給你的對手並攻擊。若一名對手有該標記，該對手獲得 1 力量；你收回該標記並獲得 1 力量。<br>EN：If you have the Sheriff token, give it to your Opponent and Attack. If an Opponent has the token, they gain 1 Power. Take back the token and gain 1 Power. |
| WIL-02 | 荒野幫，亡命之徒<br>The Wild Bunch, The Band of Outlaws | 軍械庫鑰匙<br>Keys to the Armory | 否 | 1 | 無 | 圖示：[持有警長標記者 力量 +2]；[然後 警長標記 => 對手]<br>說明：持有警長標記的鬥士獲得 2 力量。然後，將該標記交給你的對手。<br>EN：The Fighter who has the Sheriff token gains 2 Power. THEN give the token to your Opponent. |
| WIL-03 | 荒野幫，亡命之徒<br>The Wild Bunch, The Band of Outlaws | 賄賂<br>Bribe | 否 | 2 | 無 | 圖示：[格擋]；[成功] => [拿取警長標記]<br>說明：格擋你的對手的攻擊。成功：拿取警長標記。<br>EN：Block your Opponents' Attacks. Success: Take the Sheriff token. |
| WIL-04 | 荒野幫，亡命之徒<br>The Wild Bunch, The Band of Outlaws | 我們不是來聊天的<br>We Ain't Here to Talk | 否 | 2 | 無 | 圖示：[攻擊 對手的夥伴]<br>說明：攻擊你的對手的夥伴。<br>EN：Attack your Opponent's Partner. |
| WIL-05 | 荒野幫，亡命之徒<br>The Wild Bunch, The Band of Outlaws | 警長的私人加特林機槍<br>Sheriff's Personal Gatling Gun | 否 | 1 | 無 | 圖示：[若你有警長標記] => [攻擊兩名對手]；[成功] => [自身 直接傷害 1]<br>說明：若你有警長標記，攻擊兩名對手。成功：受到 1 點直接傷害。<br>EN：If you have the Sheriff token, Attack both Opponents. Success: Take 1 Direct Damage. |
| WIL-06 | 荒野幫，亡命之徒<br>The Wild Bunch, The Band of Outlaws | 亡命醫師<br>Outlaw Doc | 否 | 2 | 加入戰鬥牌庫後，公開宣布，荒野幫治療 1 HP。 | 圖示：[夥伴 治療 3 HP]<br>說明：你的夥伴治療 3 HP。<br>EN：Your Partner Heals 3 HP. |
| WIL-07 | 荒野幫，亡命之徒<br>The Wild Bunch, The Band of Outlaws | 回藏身處<br>Back to the Hideout | 否 | 1 | 加入戰鬥牌庫後，公開宣布，荒野幫治療 1 HP。 | 圖示：[自身 治療 1 HP] + [夥伴 治療 1 HP]<br>說明：你和你的夥伴各治療 1 HP。<br>EN：You and your Partner Heal 1 HP. |

數量檢核：7 筆資料列，出現次數合計 10 張。

### 梅菲斯托，黑暗代理人 / Mephisto, The Agent of Darkness

鬥士摘要：使用雙面蛇標記；部分卡牌依目前黑蛇或白蛇朝上產生不同效果。

| 編號 | 鬥士名稱 | 卡牌名稱 | 是否為起始卡 | 卡牌出現次數 | 即時獎勵 | 行動圖示與文字說明 |
| --- | --- | --- | --- | --- | --- | --- |
| MEP-01 | 梅菲斯托，黑暗代理人<br>Mephisto, The Agent of Darkness | 雙蛇<br>Twin Serpents | 是 | 1 | 無 | 圖示：[黑蛇可見 => 攻擊]；[白蛇可見 => 力量 +1]；[然後 翻轉蛇標記]<br>說明：若黑蛇可見，攻擊。若白蛇可見，獲得 1 力量。然後，翻轉蛇標記。<br>EN：If Black Serpent is visible: Attack. If White Serpent is visible: +1 Power. THEN flip Serpent Token. |
| MEP-02 | 梅菲斯托，黑暗代理人<br>Mephisto, The Agent of Darkness | 雙蛇<br>Twin Serpents | 否 | 2 | 無 | 圖示：[黑蛇可見 => 攻擊]；[白蛇可見 => 力量 +1]；[然後 翻轉蛇標記]<br>說明：若黑蛇可見，攻擊。若白蛇可見，獲得 1 力量。然後，翻轉蛇標記。<br>EN：If Black Serpent is visible: Attack. If White Serpent is visible: +1 Power. THEN flip Serpent Token. |
| MEP-03 | 梅菲斯托，黑暗代理人<br>Mephisto, The Agent of Darkness | 拖你下地獄<br>Drag You to Hell | 否 | 1 | 無 | 圖示：[若你的隊伍本回合將落敗] => [立即獲勝]<br>說明：若你的隊伍本回合因任何原因將要落敗，你立即贏得這場對戰。<br>EN：If your Team was to lose this Turn, for any reason, you instantly win the Fight. |
| MEP-04 | 梅菲斯托，黑暗代理人<br>Mephisto, The Agent of Darkness | 受詛者之怒<br>Fury of the Damned | 否 | 1 | 無 | 圖示：[若對手打出起始卡] => [對手 直接傷害 4]<br>說明：若你的對手打出其起始卡，對其造成 4 點直接傷害。<br>EN：If your Opponent plays their Starting card: Deal 4 Direct Damage to them. |
| MEP-05 | 梅菲斯托，黑暗代理人<br>Mephisto, The Agent of Darkness | 靈魂虹吸<br>Soul Siphon | 否 | 1 | 無 | 圖示：[格擋]；[成功] => [治療 X HP，X = 攻擊你的對手力量總量]<br>說明：格擋你的對手的攻擊。成功：治療等同攻擊你的對手們所擁有力量總量的 HP。<br>EN：Block your Opponents' Attacks. Success: Heal as many HP as your Attacking Opponents have Power. |
| MEP-06 | 梅菲斯托，黑暗代理人<br>Mephisto, The Agent of Darkness | 虛空之蛇<br>Serpent of the Void | 否 | 2 | 無 | 圖示：[白蛇可見 => 治療 3 HP]；[黑蛇可見 => 治療 1 HP]；[不翻轉蛇標記]<br>說明：若白蛇可見，治療 3 HP。若黑蛇可見，治療 1 HP。不要翻轉蛇標記。<br>EN：If White Serpent is visible: Heal 3 HP. If Black Serpent is visible: Heal 1 HP. Do not flip the Serpent Token. |
| MEP-07 | 梅菲斯托，黑暗代理人<br>Mephisto, The Agent of Darkness | 深淵之蛇<br>Serpent of the Pit | 否 | 2 | 無 | 圖示：[黑蛇可見 => 攻擊]；[白蛇可見 => 自身 直接傷害 1]；[不翻轉蛇標記]<br>說明：若黑蛇可見，攻擊。若白蛇可見，受到 1 點直接傷害。不要翻轉蛇標記。<br>EN：If Black Serpent is visible: Attack. If White Serpent is visible: Take 1 Direct Damage. Do not flip the Serpent Token. |

數量檢核：7 筆資料列，出現次數合計 10 張。

## 人工校對建議

1. 本文件將卡牌圖示轉為文字標籤，方便 Google Antigravity 或其他程式工作流使用。

2. 若後續要製作可遊玩的卡牌資料檔，建議再輸出 JSON/YAML，並補充 target、timing、damage_type、condition、success_effect、state_change 等欄位。

3. 妖精族鬥士板沒有單一固定起始生命值，因其需先選擇三位角色之一並使用該角色生命軌，程式化時建議拆成 character_tracks。
