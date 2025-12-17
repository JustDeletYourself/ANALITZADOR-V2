# ============================================
# ANALITZADOR DE LOGS - v2.0 (temps real)
# ============================================
# Monitoritza un fitxer de logs en temps real
# i alerta sobre possibles atacs
# ============================================

import time
import re
from collections import defaultdict
from datetime import datetime

# -------- Configuracio -------
ARXIU_LOG = "logs.txt"
INTERVAL_SEGONS = 2
INTENTS_MAXIMS = 5
# -----------------------------

def extreure_ip(linia):
    patro_ip = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
    resultat = re.search(patro_ip, linia)
    return resultat.group() if resultat else None


def es_intent_fallit(linia):
    paraules_clau = ["failed", "invalid", "authentication failure"]
    linia = linia.lower()
    return any(p in linia for p in paraules_clau)

def monitoritzar_logs():
    print("🔎 Monitoritzacion de logs iniciada(v2.0)")
    print("⏳ Esperant nous esdeveniments...\n")
    
    comptador_ips = defaultdict(int)
    
    try:
        with open(ARXIU_LOG, "r") as arxiu:
            arxiu.seek(0, 2) # Anar al final del fitxer
            
            while True:
                linia = arxiu.readline()
                
                if not linia:
                    time.sleep(INTERVAL_SEGONS)
                    continue
                
                ip = extreure_ip(linia)
                
                if ip and es_intent_fallit(linia):
                    comptador_ips[ip] += 1
                    
                    print(f"[{hora_actual()}] ⚠️ Intent fallit des de {ip} ({comptador_ips[ip]})")
                    
                    if comptador_ips[ip] == INTENTS_MAXIMS:
                        print(f"[{hora_actual()}] 🚨 Alerta: IP {ip} supera el llindar d'intents")
    
    except FileNotFoundError:
        print("❌ ERROR: No s'ha trobat el fitxer logs.txt")
        

def hora_actual():
    return datetime.now().strftime("%H:%H:%S")


if __name__ == "__main__":
    monitoritzar_logs()
    
                            
                    