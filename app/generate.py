# generate.py

from outlines import generate
from outlines.models.transformers import transformers
from outlines.samplers import greedy
from .models import EquipmentEnergyReport
from .config import MODEL_NAME

model = transformers(MODEL_NAME)
sampler = greedy()
generator = generate.json(model, EquipmentEnergyReport, sampler=sampler)

def create_prompt(text: str) -> str:
    return (
        f"다음은 장비 사용자 설명서입니다:\n\"\"\"{text}\"\"\"\n"
        "이 설명을 기반으로 JSON을 생성하세요. 날짜는 ISO 8601 형식입니다."
    )

def generate_ebc(text: str) -> EquipmentEnergyReport:
    prompt = create_prompt(text)
    return generator(prompt)
