from pydantic import BaseModel
from typing import List, Literal, Optional

class AdRequest(BaseModel):
    product_name: str
    product_description: str
    target_audience: str
    tone: Literal["premium", "juvenile", "sustainable", "fun", "elegant"]
    output_type: List[Literal["text", "image"]]

class AdResponse(BaseModel):
    copy: Optional[str] = None
    image_url: Optional[str] = None
    status: str