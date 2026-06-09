import os

filepath = 'css/style.css'
with open(filepath, 'a', encoding='utf-8') as f:
    f.write("""
/* --- 4 Advanced Visual Effects (Poison, Focus, Transform, Deck Bounce) --- */

.fighter-board-poison-flash .board-bg::after {
  content: '';
  position: absolute; inset: 0;
  background-color: rgba(142, 68, 173, 0.55);
  animation: damageFlash 0.3s ease-out forwards;
  pointer-events: none; z-index: 5;
}

.poison-damage-float {
  position: absolute;
  top: 40%; left: 50%;
  transform: translate(-50%, -50%);
  font-size: 2.4rem;
  font-weight: 900;
  color: #8e44ad;
  text-shadow: 0 0 8px rgba(142,68,173,0.8), 2px 2px 0px #fff, -2px -2px 0px #fff, 2px -2px 0px #fff, -2px 2px 0px #fff;
  pointer-events: none;
  z-index: 105;
  display: flex;
  align-items: center;
  gap: 4px;
}
.poison-damage-icon {
  width: 32px; height: 32px; filter: drop-shadow(0 0 4px #8e44ad);
}

.fighter-board-focus-aura .board-bg::after {
  content: '';
  position: absolute; inset: 0;
  border-radius: 50%;
  box-shadow: 0 0 40px rgba(155, 89, 182, 0.8) inset;
  animation: focusImplode 0.6s ease-in forwards;
  pointer-events: none; z-index: 5;
}
@keyframes focusImplode {
  0% { transform: scale(1.5); opacity: 0; }
  20% { opacity: 1; }
  100% { transform: scale(0.1); opacity: 0; }
}

.focus-float {
  position: absolute;
  top: 40%; left: 50%;
  transform: translate(-50%, -50%);
  font-size: 2rem;
  font-weight: 900;
  color: #9b59b6;
  text-shadow: 0 0 8px rgba(155,89,182,0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none;
  z-index: 105;
}

.fighter-board-transform-flash .board-bg::after {
  content: '';
  position: absolute; inset: 0;
  background-color: rgba(255, 255, 255, 0.8);
  animation: transformFlash 0.5s ease-out forwards;
  pointer-events: none; z-index: 5;
}
@keyframes transformFlash {
  0% { opacity: 0; }
  30% { opacity: 1; }
  100% { opacity: 0; }
}

.transform-float {
  position: absolute;
  top: 40%; left: 50%;
  transform: translate(-50%, -50%);
  font-size: 2rem;
  font-weight: 900;
  color: #f1c40f;
  text-shadow: 0 0 8px rgba(241,196,15,0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none;
  z-index: 105;
}

.deck-bounce {
  animation: deckBounce 0.5s ease-out forwards;
}
@keyframes deckBounce {
  0% { transform: scale(1); }
  30% { transform: scale(1.1) translateY(-5px); }
  100% { transform: scale(1); }
}
""")

print("Appended CSS v6 successfully")
