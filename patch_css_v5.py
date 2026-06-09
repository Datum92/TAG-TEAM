import os

filepath = 'css/style.css'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

new_css = """
/* --- 5 New Visual Effects (Aflame, KO, Immune, Execution, Action Aura) --- */

.aflame-burst-float {
  position: absolute;
  top: 40%; left: 50%;
  transform: translate(-50%, -50%);
  font-size: 3rem;
  pointer-events: none;
  z-index: 105;
  filter: drop-shadow(0 0 10px rgba(255, 69, 0, 0.8));
}

.ko-grayscale-flash {
  animation: grayscaleFlash 2s forwards;
}
@keyframes grayscaleFlash {
  0% { filter: grayscale(0) brightness(1); }
  10% { filter: grayscale(1) brightness(0.8); }
  90% { filter: grayscale(1) brightness(0.8); }
  100% { filter: grayscale(0) brightness(1); }
}

.ko-stamp-effect {
  position: absolute;
  top: 50%; left: 50%;
  transform: translate(-50%, -50%);
  font-size: 4.5rem;
  font-weight: 900;
  color: #ff0000;
  text-shadow: 0 0 15px rgba(255,0,0,0.9), 3px 3px 0px #000, -3px -3px 0px #000, 3px -3px 0px #000, -3px 3px 0px #000;
  pointer-events: none;
  z-index: 120;
  animation: koStamp 2s ease-in-out forwards;
}
@keyframes koStamp {
  0% { opacity: 0; transform: translate(-50%, -50%) scale(3); }
  10% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
  15% { transform: translate(-50%, -50%) scale(1.1); }
  20% { transform: translate(-50%, -50%) scale(1); }
  80% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
  100% { opacity: 0; transform: translate(-50%, -50%) scale(0.8); }
}

.fighter-board-immune-flash .board-bg::after {
  content: '';
  position: absolute; inset: 0;
  background-color: rgba(200, 200, 200, 0.5);
  box-shadow: inset 0 0 20px #fff;
  animation: damageFlash 0.4s ease-out forwards;
  pointer-events: none; z-index: 5;
}

.immune-float {
  position: absolute;
  top: 40%; left: 50%;
  transform: translate(-50%, -50%);
  font-size: 2rem;
  font-weight: 900;
  color: #ecf0f1;
  text-shadow: 0 0 8px rgba(236,240,241,0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none;
  z-index: 105;
}

.fighter-board-execution-darken .board-bg::after {
  content: '';
  position: absolute; inset: 0;
  background-color: rgba(0, 0, 0, 0.85);
  animation: damageFlash 0.5s ease-out forwards;
  pointer-events: none; z-index: 5;
}

.execution-slash-effect {
  position: absolute;
  top: 50%; left: 50%;
  width: 100%; height: 100%;
  transform: translate(-50%, -50%);
  pointer-events: none; z-index: 110;
  animation: slashCross 1s ease-out forwards;
}
@keyframes slashCross {
  0% { opacity: 0; transform: translate(-50%, -50%) scale(1.5); }
  10% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
  80% { opacity: 1; }
  100% { opacity: 0; }
}

.fighter-board-action-aura .board-bg::after {
  content: '';
  position: absolute; inset: 0;
  box-shadow: 0 0 30px rgba(255, 215, 0, 0.8) inset;
  border: 4px solid rgba(255, 215, 0, 0.8);
  animation: auraPulse 1s ease-out forwards;
  pointer-events: none; z-index: 5;
}
@keyframes auraPulse {
  0% { opacity: 0; }
  20% { opacity: 1; }
  100% { opacity: 0; }
}
"""

with open(filepath, 'a', encoding='utf-8') as f:
    f.write(new_css)

print("Appended new CSS successfully")
