import time
import random
import pandas as pd
from datetime import datetime

def monitor_sensor_industrial():
    print("🚀 Iniciando Sistema de Monitorización IoT...")
    print("📡 Conectado a Sensor de Temperatura (Simulado)...")
    
    lecturas = []
    # Simularemos 10 lecturas (puedes aumentar este número)
    for i in range(10):
        # Generamos una temperatura entre 20°C y 85°C
        temp = round(random.uniform(20.0, 85.0), 2)
        hora_actual = datetime.now().strftime("%H:%M:%S")
        
        # Lógica de Alerta (Crucial para un perfil técnico)
        estado = "NORMAL"
        if temp > 75.0:
            estado = "⚠️ ALERTA: SOBRECALENTAMIENTO"
        
        print(f"[{hora_actual}] Lectura #{i+1}: {temp}°C | Estado: {estado}")
        
        # Guardamos en nuestra lista
        lecturas.append({"Hora": hora_actual, "Temperatura_C": temp, "Estado": estado})
        
        # Esperamos 1 segundo entre lecturas (en la vida real serian minutos)
        time.sleep(1)

    # --- GUARDAR REPORTE DE MANTENIMIENTO ---
    df = pd.DataFrame(lecturas)
    df.to_csv("log_sensor_industrial.csv", index=False)
    print("\n✅ Monitoreo finalizado. Historial guardado en 'log_sensor_industrial.csv'")

if __name__ == "__main__":
    monitor_sensor_industrial()