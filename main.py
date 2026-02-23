import socket
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from llm_manager import LLMManager

def get_local_ip():
    """Get the local IP address for LAN access."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except Exception:
        return "127.0.0.1"

app = FastAPI()

llm_manager = LLMManager(
    fine_tuned_model_id="hiro5/medgemma-4b-it-sft-lora-std-classification",
    medgemma_1_5_model_id="google/medgemma-1.5-4b-it",
    device="cpu",
)

# Purpose: enable CORS for the frontend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    content = await file.read()

    if not llm_manager.is_ready():
        return {"message": "Upload failed", "analysis": "Error: Local LLM model not loaded."}

    std_risk_level = llm_manager.get_std_risk_level(content)
    professional_advice = llm_manager.get_professional_advice(content)

    return {"message": "Upload successful",
            "std_risk_level": std_risk_level,
            "professional_advice": professional_advice}

app.mount("/", StaticFiles(directory="frontend", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    local_ip = get_local_ip()
    port = 8000
    print(f"\n{'='*50}")
    print(f"   Server is starting!")
    print(f"   Local access:  http://localhost:{port}")
    print(f"   LAN access:    http://{local_ip}:{port}")
    print(f"{'='*50}\n")
    uvicorn.run(app, host="0.0.0.0", port=port)
