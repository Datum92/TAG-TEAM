import os

filepath = 'css/style.css'
css_content = '''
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
}

@keyframes floatUpFadeHeal {
  0% { opacity: 0; transform: translate(-50%, -30%) scale(0.6); }
  15% { opacity: 1; transform: translate(-50%, -50%) scale(1.1); }
  100% { opacity: 0; transform: translate(-50%, -120%) scale(1); }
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

.block-shield-icon-float {
  position: absolute;
  top: 40%;
  left: 50%;
  transform: translate(-50%, -50%);
  color: #3498db;
  filter: drop-shadow(0 0 8px rgba(52, 152, 219, 0.8)) drop-shadow(2px 2px 0px #000);
  pointer-events: none;
  animation: shieldPopFade 0.85s ease-out forwards;
  z-index: 100;
  width: 80px;
  height: 80px;
}

.block-shield-svg {
  width: 100%;
  height: 100%;
}

@keyframes shieldPopFade {
  0% { opacity: 0; transform: translate(-50%, -50%) scale(0.5); }
  20% { opacity: 1; transform: translate(-50%, -50%) scale(1.3); }
  40% { opacity: 1; transform: translate(-50%, -50%) scale(1.1); }
  100% { opacity: 0; transform: translate(-50%, -80%) scale(1.2); }
}
'''

with open(filepath, 'a', encoding='utf-8') as f:
    f.write(css_content)

print("Appended CSS successfully")
