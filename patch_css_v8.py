import os

filepath = 'css/style.css'
with open(filepath, 'a', encoding='utf-8') as f:
    f.write("""
/* --- Deck Draw Ghost Effect --- */
.deck-draw-ghost {
  position: fixed;
  z-index: 9999;
  pointer-events: none;
  animation: ghostFly 0.5s cubic-bezier(0.25, 1, 0.5, 1) forwards;
  opacity: 0.8;
  box-shadow: 0 4px 15px rgba(0,0,0,0.4);
}
@keyframes ghostFly {
  0% { transform: translateY(0) scale(1) rotate(0deg); opacity: 0.8; }
  100% { transform: translateY(-100px) scale(0.5) rotate(15deg); opacity: 0; }
}
""")

print("Appended CSS v8 successfully")
