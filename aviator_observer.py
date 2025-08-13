import pyautogui
import pytesseract
from PIL import Image
import time
import winsound
from database import AviatorDB

# Configuration: pour capturer les 4 dernières valeurs
SCREEN_REGION = (720, 280, 195, 25)  # Zone des 4 derniers crashs
INTERVAL = 3  # secondes entre chaque capture
SEUIL = 1.5
N_PERTE = 4

# Historique en mémoire
derniere_sequence = []  # Les 4 dernières valeurs précédemment détectées

# Base de données
db = AviatorDB()

# Fonction pour capturer la zone de l'écran

def capture_zone(region):
    screenshot = pyautogui.screenshot(region=region)
    return screenshot

# Fonction pour extraire les 4 derniers crashs avec OCR
def extraire_quatre_derniers_crashs(image):
    texte = pytesseract.image_to_string(image, config='--psm 6')
    print("[DEBUG] Texte OCR brut :", repr(texte))
    # Extraction des 4 premiers nombres trouvés
    import re
    crashs = re.findall(r"(\d+\.\d+)x?", texte)
    return [float(c) for c in crashs[:4]] if len(crashs) >= 4 else None

# Fonction pour détecter le motif de pertes

def motif_pertes(crashs, seuil=SEUIL, n_perte=N_PERTE):
    count = 0
    for c in crashs:
        if c < seuil:
            count += 1
        else:
            count = 0
        if count >= n_perte:
            return True
    return False

# Fonction pour notifier

def notifier():
    print("\n[ALERTE] Motif détecté : préparez-vous à parier !")
    winsound.Beep(1000, 700)

if __name__ == "__main__":
    print("Observation en cours... Appuyez sur Ctrl+C pour arrêter.")
    cpt = 0
    while True:
        img = capture_zone(SCREEN_REGION)
        # Sauvegarde la capture pour debug
        # img.save(f"debug_capture_{cpt}.png")
        cpt += 1
        
        # Extraire les 4 derniers crashs
        quatre_crashs = extraire_quatre_derniers_crashs(img)
        
        if quatre_crashs is not None:
            # Comparer avec la séquence précédente
            if quatre_crashs != derniere_sequence:
                derniere_sequence = quatre_crashs.copy()
                
                # Sauvegarder chaque nouveau crash dans la base
                nouveau_crash = quatre_crashs[0]  # Le plus récent
                db.ajouter_crash(nouveau_crash, quatre_crashs)
                
                print(f"Nouvelle séquence détectée: {quatre_crashs}")
                print(f"Crash sauvegardé en base: {nouveau_crash}")
                
                # Afficher les stats
                stats = db.obtenir_statistiques()
                print(f"Stats DB: {stats['total']} crashs, moyenne: {stats['moyenne']}")
                
                # Vérifier si les 4 derniers sont < 1.5
                if all(c < SEUIL for c in quatre_crashs):
                    print(f"MOTIF DÉTECTÉ! 4 crashs < {SEUIL}: {quatre_crashs}")
                    notifier()
                    time.sleep(10)  # Pause pour éviter les alertes multiples
            else:
                print(f"Même séquence, partie en cours: {quatre_crashs}")
        else:
            print("Impossible de détecter 4 crashs")
        
        time.sleep(INTERVAL)
