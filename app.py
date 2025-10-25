from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from PIL import Image
import os
import io
import uuid
import numpy as np
import cv2
from ultralytics import YOLO

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

model_path = "/Users/aryanmathur/Desktop/OELP24/Deb Detection/weights/best.pt"  
model = YOLO(model_path)

@app.post("/predict/")
async def predict(file: UploadFile = File(...)):
    try:
        file_bytes = await file.read()

        image = Image.open(io.BytesIO(file_bytes))
        image_np = np.array(image)

        image_bgr = cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)

        results = model.predict(image_bgr)

        if results[0].boxes.cls.shape[0] > 0:  
            predicted_class = results[0].names[results[0].boxes.cls[0].item()]
            confidence = results[0].boxes.conf[0].item()
        else:
            return JSONResponse(content={"error": "No debris detected in the image"}, status_code=400)

        image_filename = f"predicted_image_{uuid.uuid4()}.jpg"

        annotated_image = results[0].plot()

        annotated_pil_image = Image.fromarray(annotated_image)

        annotated_pil_image.save(f"static/{image_filename}")

        return JSONResponse(content={
            "message": "Prediction successful!",
            "image_url": f"http://127.0.0.1:8000/static/{image_filename}",
            "predicted_class": predicted_class,
            "confidence": confidence
        })

    except Exception as e:
        return JSONResponse(content={"error": f"An error occurred: {str(e)}"}, status_code=500)
