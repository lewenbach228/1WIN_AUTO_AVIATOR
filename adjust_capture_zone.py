import pyautogui
import time
from PIL import Image

# Script interactif pour ajuster visuellement la zone de capture
print("Utilisez les flèches du clavier pour déplacer la zone, +/- pour ajuster la taille, S pour sauvegarder, Q pour quitter.")

# Valeurs initiales (premier élément seulement)
x, y, w, h = 720, 280, 195, 25
step = 5  # Plus fin pour ajuster précisément

while True:
    img = pyautogui.screenshot(region=(x, y, w, h))
    img = img.resize((w*2, h*2))  # Agrandir pour mieux voir
    img.show()
    print(f"Zone actuelle : x={x}, y={y}, w={w}, h={h}")
    cmd = input("Commande (g/d/h/b/+/-/s/q) : ").strip().lower()
    if cmd == 'g':
        x -= step
    elif cmd == 'd':
        x += step
    elif cmd == 'h':
        y -= step
    elif cmd == 'b':
        y += step
    elif cmd == '+':
        w += step
        h += step
    elif cmd == '-':
        w = max(10, w-step)
        h = max(10, h-step)
    elif cmd == 's':
        img = pyautogui.screenshot(region=(x, y, w, h))
        img.save("zone_capture_finale.png")
        print(f"Zone sauvegardée : ({x}, {y}, {w}, {h}) dans zone_capture_finale.png")
    elif cmd == 'q':
        print(f"Zone finale : ({x}, {y}, {w}, {h})")
        break
    else:
        print("Commande inconnue.")
    time.sleep(0.5)
    # Note: fermeture automatique de l'image précédente gérée par le système
