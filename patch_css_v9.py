import os

filepath = 'css/style.css'
with open(filepath, 'a', encoding='utf-8') as f:
    f.write("""
/* --- Scatter classes and Specific Character Effects --- */

.rage-float {
  position: absolute; top: 80%; left: 20%; transform: translate(-50%, -50%);
  font-size: 1.8rem; font-weight: 900; color: #e74c3c;
  text-shadow: 0 0 8px rgba(231,76,60,0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none; z-index: 105;
}
.fighter-board-rage-pulse .board-bg::after {
  content: ''; position: absolute; inset: 0;
  box-shadow: 0 0 40px rgba(231, 76, 60, 0.6) inset;
  animation: auraPulse 0.8s ease-out forwards;
  pointer-events: none; z-index: 5;
}

.sheriff-float {
  position: absolute; top: 15%; left: 80%; transform: translate(-50%, -50%);
  font-size: 2.2rem; font-weight: 900; color: #f1c40f;
  text-shadow: 0 0 10px rgba(241,196,15,1), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none; z-index: 105;
}
.fighter-board-sheriff-flash .board-bg::after {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(255,255,255,0) 0%, rgba(241,196,15,0.4) 50%, rgba(255,255,255,0) 100%);
  animation: damageFlash 0.5s ease-out forwards;
  pointer-events: none; z-index: 5;
}

.ships-float {
  position: absolute; top: 80%; left: 80%; transform: translate(-50%, -50%);
  font-size: 1.8rem; font-weight: 900; color: #3498db;
  text-shadow: 0 0 8px rgba(52,152,219,0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none; z-index: 105;
}

.divine-float {
  position: absolute; top: 15%; left: 50%; transform: translate(-50%, -50%);
  font-size: 2rem; font-weight: 900; color: #f1c40f;
  text-shadow: 0 0 15px rgba(241,196,15,0.9), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none; z-index: 105;
}
.fighter-board-divine-flash .board-bg::after {
  content: ''; position: absolute; inset: 0;
  background-color: rgba(241, 196, 15, 0.3);
  box-shadow: 0 0 30px rgba(255, 255, 255, 0.8) inset;
  animation: damageFlash 0.6s ease-out forwards;
  pointer-events: none; z-index: 5;
}

.golem-protect-float {
  position: absolute; top: 85%; left: 50%; transform: translate(-50%, -50%);
  font-size: 1.8rem; font-weight: 900; color: #95a5a6;
  text-shadow: 0 0 8px rgba(149,165,166,0.8), 2px 2px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
  pointer-events: none; z-index: 105;
}
.fighter-board-golem-flash .board-bg::after {
  content: ''; position: absolute; inset: 0;
  border: 6px solid #7f8c8d;
  box-shadow: 0 0 15px rgba(127,140,141,0.8) inset;
  animation: damageFlash 0.8s ease-out forwards;
  pointer-events: none; z-index: 5;
}
""")

print("Appended CSS v9 successfully")
