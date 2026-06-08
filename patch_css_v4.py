import os

filepath = 'css/style.css'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_css = """/* --- Fighter Damage Visual Effects --- */
.fighter-board-hit {
  animation: boardShake 0.3s ease-in-out forwards;
}"""

# We will locate the end of the file starting from target_css and replace everything after it.
if target_css in content:
    index = content.find(target_css)
    content = content[:index]
else:
    print("Could not find target_css")

new_css = """/* --- Fighter Damage Visual Effects --- */
.fighter-board-hit {
  animation: boardShake 0.3s ease-in-out forwards;
}

.fighter-board-damage-flash .board-bg::after {
  content: '';
  position: absolute;
  inset: 0;
  background-color: rgba(255, 0, 0, 0.45);
  animation: damageFlash 0.25s ease-out forwards;
  pointer-events: none;
  z-index: 5;
}

@keyframes boardShake {
  0% { transform: translateX(0); }
  25% { transform: translateX(-6px) rotate(-1.5deg); }
  50% { transform: translateX(5px) rotate(1deg); }
  75% { transform: translateX(-3px) rotate(-0.5deg); }
  100% { transform: translateX(0); }
}

@keyframes damageFlash {
  0% { opacity: 1; }
  100% { opacity: 0; }
}

/* HP cell transition */
.hp-cell {
  transition: background-color 0.4s ease-out, box-shadow 0.4s ease-out, border-color 0.4s ease-out;
}

/* --- Heal Visual Effects --- */
.fighter-board-heal-glow .board-bg::after {
  content: '';
  position: absolute;
  inset: 0;
  background-color: rgba(46, 204, 113, 0.45);
  animation: healGlow 0.35s ease-out forwards;
  pointer-events: none;
  z-index: 5;
}

@keyframes healGlow {
  0% { opacity: 1; box-shadow: 0 0 20px rgba(46, 204, 113, 0.8) inset; }
  100% { opacity: 0; box-shadow: 0 0 0px rgba(46, 204, 113, 0) inset; }
}

/* --- Block Visual Effects --- */
.fighter-board-block-pulse .board-bg::after {
  content: '';
  position: absolute;
  inset: 0;
  border: 4px solid rgba(52, 152, 219, 0.8);
  box-shadow: 0 0 15px rgba(52, 152, 219, 0.5) inset;
  animation: blockPulse 0.4s ease-out forwards;
  pointer-events: none;
  z-index: 5;
}

@keyframes blockPulse {
  0% { opacity: 1; transform: scale(0.95); }
  50% { opacity: 1; transform: scale(1.02); }
  100% { opacity: 0; transform: scale(1.05); }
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

/* --- New Visual Effects Animations (Extended Duration & Direction) --- */
@keyframes floatUpFadeExtended {
  0% { opacity: 0; transform: translate(-50%, -30%) scale(0.6); }
  10% { opacity: 1; transform: translate(-50%, -50%) scale(1.1); }
  80% { opacity: 1; transform: translate(-50%, -80%) scale(1.05); }
  100% { opacity: 0; transform: translate(-50%, -100%) scale(1); }
}

@keyframes floatDownFadeExtended {
  0% { opacity: 0; transform: translate(-50%, -30%) scale(0.6); }
  10% { opacity: 1; transform: translate(-50%, -10%) scale(1.1); }
  80% { opacity: 1; transform: translate(-50%, 20%) scale(1.05); }
  100% { opacity: 0; transform: translate(-50%, 40%) scale(1); }
}

@keyframes shieldPopFadeExtended {
  0% { opacity: 0; transform: translate(-50%, -50%) scale(0.5); }
  10% { opacity: 1; transform: translate(-50%, -50%) scale(1.3); }
  20% { opacity: 1; transform: translate(-50%, -50%) scale(1.1); }
  80% { opacity: 1; transform: translate(-50%, -65%) scale(1.15); }
  100% { opacity: 0; transform: translate(-50%, -80%) scale(1.2); }
}

.positive-value-float-up {
  animation: floatUpFadeExtended 1.85s ease-out forwards;
}

.negative-value-float-down {
  animation: floatDownFadeExtended 1.85s ease-out forwards;
}

.shield-pop-extended {
  animation: shieldPopFadeExtended 1.85s ease-out forwards;
}

/* --- Shared Floating Element Styles --- */
.attack-damage-float, .direct-damage-float, .heal-number-float {
  position: absolute;
  top: 40%;
  left: 50%;
  transform: translate(-50%, -50%);
  font-size: 2.4rem;
  font-weight: 900;
  pointer-events: none;
  z-index: 100;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
}

.attack-damage-float {
  color: #ff3333;
  text-shadow: 0 0 8px rgba(255,0,0,0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
}
.attack-damage-icon {
  width: 32px; height: 32px; filter: drop-shadow(0 0 4px #ff0000);
}

.direct-damage-float {
  color: #990000;
  text-shadow: 0 0 8px rgba(153,0,0,0.8), 2px 2px 0px #fff, -2px -2px 0px #fff, 2px -2px 0px #fff, -2px 2px 0px #fff;
}
.direct-damage-icon {
  width: 32px; height: 32px; filter: drop-shadow(0 0 4px #990000);
}

.heal-number-float {
  color: #2ecc71;
  text-shadow: 0 0 8px rgba(46, 204, 113, 0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
}
.heal-plus-icon {
  font-size: 1.8rem; filter: drop-shadow(0 0 4px #2ecc71);
}

.block-shield-icon-float {
  position: absolute; top: 40%; left: 50%;
  transform: translate(-50%, -50%);
  color: #3498db;
  filter: drop-shadow(0 0 8px rgba(52, 152, 219, 0.8)) drop-shadow(2px 2px 0px #000);
  pointer-events: none;
  z-index: 100;
  width: 80px; height: 80px;
}
.block-shield-svg { width: 100%; height: 100%; }

.strength-change-float {
  position: absolute;
  top: 20%; left: 70%;
  transform: translate(-50%, -50%);
  font-size: 2rem;
  font-weight: 900;
  pointer-events: none;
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

/* Heal Particles CSS */
.heal-particle-plus-small {
  position: absolute;
  color: #2ecc71;
  font-size: 1.2rem;
  font-weight: 900;
  text-shadow: 0 0 6px rgba(46, 204, 113, 0.8), 1px 1px 0px #000, -1px -1px 0px #000, 1px -1px 0px #000, -1px 1px 0px #000;
  animation: healParticleFloat 1.2s ease-in-out infinite alternate;
}

.hp-p1 { top: -15px; left: -15px; animation-delay: 0s; }
.hp-p2 { top: 15px; right: -20px; animation-delay: 0.3s; }
.hp-p3 { top: -20px; right: 0px; animation-delay: 0.6s; }
.hp-p4 { bottom: -20px; left: 0px; animation-delay: 0.9s; }

@keyframes healParticleFloat {
  0% { transform: translateY(0) scale(0.6); opacity: 0.5; }
  100% { transform: translateY(-8px) scale(1.2); opacity: 1; }
}

"""

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content + new_css)

print("Replaced CSS successfully")
