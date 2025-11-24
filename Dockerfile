FROM python:3.11-slim

WORKDIR /app

# 패키지 설치 (SSL 인증서 오류 우회를 위해 trusted-host 옵션 추가)
COPY requirements.txt .
RUN pip install --no-cache-dir --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt

# 소스 복사
COPY . .

CMD ["python", "app.py"]
