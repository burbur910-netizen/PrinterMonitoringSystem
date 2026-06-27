from fastapi import FastAPI

app = FastAPI(
    title="FVBB Printer Monitoring System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "organization": "Toshkent shahar FVBB",
        "system": "Printer Monitoring System",
        "status": "Online"
    }

@app.get("/ping")
def ping():
    return {
        "message": "Server ishlayapti"
    }
