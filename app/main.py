from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from app.schemas import AdRequest, AdResponse
from app.core.safety import is_input_safe
from app.core.text_engine import generate_copy
from app.core.image_engine import generate_ad_image
import os

app = FastAPI(
    title="AdGenie API",
    description="Asistente multimodal para generación de anuncios de ecommerce."
)

app.mount("/generated", StaticFiles(directory="/tmp/generated"), name="generated")

@app.post("/api/v1/generate", response_model=AdResponse)
async def generate_ad(request: AdRequest):
    full_input = " ".join([request.product_name, request.product_description, request.target_audience])
    if not is_input_safe(full_input):
        raise HTTPException(status_code=400, detail="Input contains unsafe or deceptive content.")

    copy = None
    image_url = None

    if "text" in request.output_type:
        copy = generate_copy(
            request.product_name,
            request.product_description,
            request.target_audience,
            request.tone
        )

    if "image" in request.output_type:
        image_url = generate_ad_image(
            request.product_name,
            request.target_audience,
            request.tone
        )

    return AdResponse(copy=copy, image_url=image_url, status="success")