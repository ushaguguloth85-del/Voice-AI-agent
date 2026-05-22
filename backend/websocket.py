@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("Client connected")

    while True:
        data = await websocket.receive_text()
        print("Received:", data)

        response = await process_user_message(data)
        print("Response:", response)

        await websocket.send_text(response) 
