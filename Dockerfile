# Python 3.10 슬림 버전 사용
FROM python:3.10-slim

# 작업 디렉토리 설정
WORKDIR /app

# app 폴더 복사
COPY ./app /app/app

# requirements.txt 복사
COPY ./requirements.txt /app/requirements.txt

# 패키지 설치
RUN pip install --upgrade pip
RUN pip install -r /app/requirements.txt

# saved 폴더 생성 (EBC JSON 저장용)
RUN mkdir -p /app/saved

# FastAPI 서버 실행
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
