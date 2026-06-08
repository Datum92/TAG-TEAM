import os

filepath = 'css/style.css'
css_content = '''
/* --- New Visual Effects (Attack, Direct, Heal, Power) --- */
.attack-damage-float {
  position: absolute;
  top: 40%;
  left: 50%;
  transform: translate(-50%, -50%);
  color: #ff3333;
  font-size: 2.4rem;
  font-weight: 900;
  text-shadow: 0 0 8px rgba(255,0,0,0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none;
  animation: floatUpFade 0.85s ease-out forwards;
  z-index: 100;
  display: flex;
  align-items: center;
  gap: 4px;
}

.attack-damage-icon {
  width: 32px;
  height: 32px;
  filter: drop-shadow(0 0 4px #ff0000);
}

.direct-damage-float {
  position: absolute;
  top: 40%;
  left: 50%;
  transform: translate(-50%, -50%);
  color: #990000;
  font-size: 2.4rem;
  font-weight: 900;
  text-shadow: 0 0 8px rgba(153,0,0,0.8), 2px 2px 0px #fff, -2px -2px 0px #fff, 2px -2px 0px #fff, -2px 2px 0px #fff;
  pointer-events: none;
  animation: floatUpFade 0.85s ease-out forwards;
  z-index: 100;
  display: flex;
  align-items: center;
  gap: 4px;
}

.direct-damage-icon {
  width: 32px;
  height: 32px;
  filter: drop-shadow(0 0 4px #990000);
}

.fighter-board-direct-flash .board-bg::after {
  content: '';
  position: absolute;
  inset: 0;
  background-color: rgba(128, 0, 0, 0.6);
  animation: damageFlash 0.25s ease-out forwards;
  pointer-events: none;
  z-index: 5;
}

.heal-number-float {
  position: absolute;
  top: 40%;
  left: 50%;
  transform: translate(-50%, -50%);
  color: #2ecc71;
  font-size: 2.4rem;
  font-weight: 900;
  text-shadow: 0 0 8px rgba(46, 204, 113, 0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none;
  animation: floatUpFadeHeal 0.85s ease-out forwards;
  z-index: 100;
  display: flex;
  align-items: center;
  gap: 6px;
}

.heal-plus-icon {
  font-size: 1.8rem;
  filter: drop-shadow(0 0 4px #2ecc71);
}

.strength-change-float {
  position: absolute;
  top: 20%;
  left: 70%;
  transform: translate(-50%, -50%);
  font-size: 2rem;
  font-weight: 900;
  pointer-events: none;
  animation: strengthPopFade 0.9s ease-out forwards;
  z-index: 110;
  display: flex;
  align-items: center;
  gap: 4px;
}

.strength-up {
  color: #f1c40f;
  text-shadow: 0 0 8px rgba(241, 196, 15, 0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
}

.strength-down {
  color: #7f8c8d;
  text-shadow: 0 0 8px rgba(127, 140, 141, 0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
}

@keyframes strengthPopFade {
  0% { opacity: 0; transform: translate(-50%, -10%) scale(0.5); }
  20% { opacity: 1; transform: translate(-50%, -30%) scale(1.4); }
  40% { opacity: 1; transform: translate(-50%, -30%) scale(1.1); }
  100% { opacity: 0; transform: translate(-50%, -80%) scale(1.2); }
}
'''

with open(filepath, 'a', encoding='utf-8') as f:
    f.write(css_content)

print("Appended CSS successfully")
