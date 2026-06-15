# backend/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from thread_counter import counter
import base64


app = FastAPI(title="TexCount AI API", description="Fabric Thread Counter")

# CORS - Sab kuch allow kar do for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Sab origins allow
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ImageRequest(BaseModel):
    image: str

class ImageResponse(BaseModel):
    epi: int
    ppi: int
    confidence: int
    process_time: int

@app.get("/")
async def root():
    return {"message": "TexCount AI Backend is running", "status": "healthy"}

@app.post("/analyze")
async def analyze_image(request: ImageRequest):
    try:
        print("Received image, length:", len(request.image))
        result = counter.analyze(request.image)
        print("Result:", result)
        return result
    except Exception as e:
        print("Error:", str(e))
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)