# save_utiils.py

import os
import json
from app.models import EquipmentEnergyReport

def save_report_to_file(report: EquipmentEnergyReport):
    os.makedirs("saved", exist_ok=True)
    filename = f"{report.equipment_id}_{report.timestamp.date()}.json"
    filepath = os.path.join("saved", filename)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(report.model_dump(), f, indent=2, ensure_ascii=False, default=str)  # ← 수정 포인트!

    print(f"[✔] 저장 완료: {filepath}")
    return filepath