from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

LTX_API = "https://lightricks-ltx-video-distilled.hf.space/run/text_to_video"


@app.get("/")
def home():
    return {
        "status": "3D Motion AI Backend Ready"
    }


@app.post("/generate")
def generate(data: dict):

    prompt = data.get("prompt", "").strip()

    if not prompt:
        return {"error": "Please enter a prompt"}

    payload = {
        "prompt": prompt,
        "negative_prompt": "",
        "input_image_filepath": "",
        "input_video_filepath": "",
        "height_ui": 1280,
        "width_ui": 720,
        "mode": "text-to-video",
        "duration_ui": 8,
        "ui_frames_to_use": 257,
        "seed_ui": 0,
        "randomize_seed": True,
        "ui_guidance_scale": 3.0,
        "improve_texture_flag": True
    }

    response = requests.post(
        LTX_API,
        json=payload,
        timeout=600
    )

    response.raise_for_status()

    return response.json()