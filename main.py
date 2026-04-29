from fastapi import FastAPI, UploadFile, File, BackgroundTasks, WebSocket
import shutil
import logging

app = FastAPI()

logging.basicConfig(level=logging.INFO)

@app.get("/")
def read_root():
    logging.info("Root endpoint called")
    return {"message": "Backend running"}

# Dummy data
doctors = [{"id": 1, "name": "Dr. Strange"}, {"id": 2, "name": "Dr. Who"}]
patients = [{"id": 1, "name": "John"}, {"id": 2, "name": "Jane"}]

@app.get("/doctors")
def get_doctors(skip: int = 0, limit: int = 10):
    return doctors[skip:skip+limit]

@app.get("/patients")
def get_patients(skip: int = 0, limit: int = 10):
    return patients[skip:skip+limit]

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    with open(f"uploads_{file.filename}", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"filename": file.filename}

def notify():
    print("Appointment booked!")

@app.post("/appointment")
def book_appointment(background_tasks: BackgroundTasks):
    background_tasks.add_task(notify)
    return {"status": "Appointment booked"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"Message: {data}")
