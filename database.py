import sqlite3
from datetime import datetime

class AviatorDB:
    def __init__(self, db_path="aviator_data.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Créer la table si elle n'existe pas"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS crashs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME,
                valeur REAL,
                sequence_complete TEXT
            )
        ''')
        conn.commit()
        conn.close()
    
    def ajouter_crash(self, valeur, sequence_complete):
        """Ajouter un nouveau crash à la base"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO crashs (timestamp, valeur, sequence_complete)
            VALUES (?, ?, ?)
        ''', (datetime.now(), valeur, str(sequence_complete)))
        conn.commit()
        conn.close()
    
    def obtenir_historique(self, limite=100):
        """Récupérer les derniers crashs"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT timestamp, valeur, sequence_complete 
            FROM crashs 
            ORDER BY timestamp DESC 
            LIMIT ?
        ''', (limite,))
        resultats = cursor.fetchall()
        conn.close()
        return resultats
    
    def obtenir_statistiques(self):
        """Statistiques de base"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*), AVG(valeur), MIN(valeur), MAX(valeur) FROM crashs')
        stats = cursor.fetchone()
        conn.close()
        return {
            'total': stats[0],
            'moyenne': round(stats[1], 2) if stats[1] else 0,
            'minimum': stats[2],
            'maximum': stats[3]
        }
