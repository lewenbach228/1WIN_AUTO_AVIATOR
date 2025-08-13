import pyautogui
import time

print("Placez votre souris sur le coin supérieur gauche de la zone à surveiller et appuyez sur Entrée...")
input()
x1, y1 = pyautogui.position()
print(f"Coin supérieur gauche : {x1}, {y1}")

print("Placez votre souris sur le coin inférieur droit de la zone à surveiller et appuyez sur Entrée...")
input()
x2, y2 = pyautogui.position()
print(f"Coin inférieur droit : {x2}, {y2}")

largeur = x2 - x1
hauteur = y2 - y1
print(f"SCREEN_REGION = ({x1}, {y1}, {largeur}, {hauteur})")
print("Copiez cette valeur dans votre script principal.")
