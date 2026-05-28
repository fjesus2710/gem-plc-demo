import time
import random
from fastapi import FastAPI

app = FastAPI(title="GEM-Gateway PLC Demo")

def simular_lectura_allen_bradley():
    return {
        "status": "ONLINE",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "variables": {
            "temperatura": round(random.uniform(70.0, 85.0), 1),
            "voltaje": round(random.uniform(218.0, 224.0), 1),
            "amperaje": round(random.uniform(10.5, 15.2), 1),
            "rpm": random.randint(1100, 1250)
        }
    }

@app.get("/")
def inicio():
    return {"mensaje": "API de telemetría GEM corriendo con éxito. Usa /api/plc/lectura"}

@app.get("/api/plc/lectura")
def obtener_lectura():
    try:
        data = simular_lectura_allen_bradley()
        return data
    except Exception as e:
        return {"status": "ERROR", "message": str(e)}