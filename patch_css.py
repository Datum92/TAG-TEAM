import os

filepath = 'css/style.css'
css_content = '''
/* --- Fighter Damage Visual Effects --- */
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

.damage-number-float {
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
}

@keyframes floatUpFade {
  0% { opacity: 0; transform: translate(-50%, -30%) scale(0.6); }
  15% { opacity: 1; transform: translate(-50%, -50%) scale(1.1); }
  100% { opacity: 0; transform: translate(-50%, -120%) scale(1); }
}

/* HP cell transition */
.hp-cell {
  transition: background-color 0.4s ease-out, box-shadow 0.4s ease-out, border-color 0.4s ease-out;
}
'''

with open(filepath, 'a', encoding='utf-8') as f:
    f.write(css_content)

print("Appended CSS successfully")
