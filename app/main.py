from fastapi import FastAPI
from pydantic import BaseModel
from app.predict import predict_failure
from app.database import create_database, save_prediction


create_database()

app = FastAPI(
    title="EdgeWise AI",
    description="Edge AI Predictive Maintenance API",
    version="1.0"
)

# Input model
class MachineInput(BaseModel):
    Type: int
    air_temperature: float
    process_temperature: float
    rotational_speed: int
    torque: float
    tool_wear: int

@app.get("/")
def home():
    return {
        "message": "Welcome to EdgeWise AI"
    }

@app.post("/predict")
def predict(data: MachineInput):

    machine_data = [
        data.Type,
        data.air_temperature,
        data.process_temperature,
        data.rotational_speed,
        data.torque,
        data.tool_wear
    ]

    result = predict_failure(machine_data)
    save_prediction(result, data.Type)

    return result