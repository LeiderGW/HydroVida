from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import asyncio
import random

app = FastAPI()

# Servir archivos estáticos (HTML)
app.mount("/static", StaticFiles(directory="static"), name="static")



# from fastapi.responses import FileResponse

@app.get("/")
async def root():
    return FileResponse("static/index.html")

# WebSocket
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    
    while True:
        # Simulación de datos (puedes reemplazar con serial)
        data = {
            "water": random.randint(0, 100),
            "battery": random.randint(0, 100),
            "energy": random.randint(0, 100),
            "raining": random.choice([True, False]),
            "waterflow": random.randint(0, 100)
        }

        await websocket.send_json(data)
        await asyncio.sleep(1)  # cada segundo


if __name__ == "__main__":
    import uvicorn
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False, log_level="warning")
