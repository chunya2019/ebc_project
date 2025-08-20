# main.py

from fastapi import FastAPI, Form, UploadFile, File
from app.generate import generate_ebc
from app.pdf_utils import extract_text_from_pdf
from app.models import EquipmentEnergyReport
from app.save_utils import save_report_to_file
import tempfile

app = FastAPI()

# 루트 경로 응답 추가
@app.get("/")
def read_root():
    return {"message": "EBC FastAPI Server Running"}

@app.post("/generate-ebc", response_model=EquipmentEnergyReport)
async def generate_from_text(manual: str = Form(...)):
    """
    사용자가 텍스트로 입력한 매뉴얼을 기반으로 EBC JSON 생성.
    JSON은 응답으로 반환되며, 동시에 saved/ 디렉토리에 저장됨.
    """
    report = generate_ebc(manual)
    save_report_to_file(report)
    return report


@app.post("/generate-ebc/pdf", response_model=EquipmentEnergyReport)
async def generate_from_pdf(pdf: UploadFile = File(...)):
    """
    사용자가 업로드한 PDF에서 텍스트를 추출하여 EBC JSON 생성.
    JSON은 응답으로 반환되며, 동시에 saved/ 디렉토리에 저장됨.
    """
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        contents = await pdf.read()
        tmp.write(contents)
        tmp_path = tmp.name

    text = extract_text_from_pdf(tmp_path)
    report = generate_ebc(text)
    save_report_to_file(report)
    return report
