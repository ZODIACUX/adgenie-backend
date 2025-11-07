from diffusers import StableDiffusionXLPipeline
import torch
import uuid
import os

OUTPUT_DIR = "/tmp/generated"
os.makedirs(OUTPUT_DIR, exist_ok=True)

pipe = StableDiffusionXLPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-base-1.0",
    torch_dtype=torch.float16,
    use_safetensors=True,
    variant="fp16"
).to("cuda")

def generate_ad_image(product: str, audience: str, tone: str) -> str:
    style_map = {
        "premium": "minimalist, luxury product photography, soft shadows",
        "juvenile": "vibrant colors, dynamic pose, urban setting",
        "sustainable": "natural light, earth tones, nature background",
        "fun": "cartoon style, bright colors, playful composition",
        "elegant": "high fashion, soft focus, studio lighting"
    }
    prompt = f"Professional advertisement for {product}, targeting {audience}. {style_map[tone]}. High resolution, photorealistic."
    image = pipe(prompt=prompt, num_inference_steps=30).images[0]
    filename = f"ad_{uuid.uuid4().hex[:8]}.png"
    filepath = os.path.join(OUTPUT_DIR, filename)
    image.save(filepath)
    return f"/generated/{filename}"