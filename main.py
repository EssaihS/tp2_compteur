from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
import os, json

app = FastAPI()

if not os.path.exists("static"):
    os.makedirs("static")

app.mount("/static", StaticFiles(directory="static"), name="static")

counter = 0
user_connections = [] 

@app.get("/")
async def root():

    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/increment")
async def increment():

    global counter
    counter += 1
    await broadcast_counter()
    return JSONResponse({"counterValue": counter})

@app.post("/decrement")
async def decrement():

    global counter
    counter -= 1
    await broadcast_counter()
    return JSONResponse({"counterValue": counter})

@app.get("/get-counter")
async def get_counter():
    return JSONResponse({"counterValue": counter})

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    global user_connections
    await websocket.accept()
    user_connections.append(websocket)
    print("Nouvelle connexion WebSocket !")

    try:
        while True:

            data = await websocket.receive_text()
    except WebSocketDisconnect:
        user_connections.remove(websocket)
        print("Un client s'est déconnecté.")
    except Exception as e:
        print("Erreur WebSocket :", e)

async def broadcast_counter():

    global user_connections, counter
    data = json.dumps({"counterValue": counter})
    for ws in user_connections:
        try:
            await ws.send_text(data)
        except:
            pass  
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
