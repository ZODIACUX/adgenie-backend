from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

MODEL_NAME = "microsoft/Phi-3-mini-4k-instruct"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16,
    device_map="auto",
    trust_remote_code=True
)

def generate_copy(product_name: str, description: str, audience: str, tone: str) -> str:
    prompt = f"""
    Eres un experto en marketing digital para ecommerce.
    Escribe una descripción persuasiva para un producto llamado "{product_name}".
    Descripción del producto: {description}
    Público objetivo: {audience}
    Tono deseado: {tone}
    Sé breve (máximo 25 palabras), atractivo y enfocado en beneficios.
    """
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=60,
        do_sample=True,
        temperature=0.7,
        top_p=0.9
    )
    raw = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return raw.split("Tono deseado:")[-1].strip()