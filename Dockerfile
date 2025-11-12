# 1. 베이스 이미지 선택
# miniconda 환경이 아닌, 깨끗한 파이썬 3.11 이미지를 사용합니다.
FROM python:3.11-slim

# 2. 컨테이너 내부의 작업 폴더 설정
WORKDIR /app

# 3. requirements.txt 파일을 먼저 복사 (캐시 활용을 위해)
COPY requirements.txt .

# 4. pip를 사용해 라이브러리 설치
# (컨테이너 안에서 실행되는 명령어입니다)
RUN pip install --no-cache-dir -r requirements.txt

# 5. 나머지 모든 파일 (app.py, project_data.json, templates/ 폴더 등) 복사
COPY . .

# 6. Flask 앱이 5000번 포트를 사용한다고 Docker에게 알림
EXPOSE 5000

# 7. 컨테이너가 시작될 때 실행할 최종 명령어
# 2단계에서 우리가 실행한 'python app.py'와 동일합니다.
# app.py의 host='0.0.0.0' 설정 덕분에 컨테이너 외부에서 접속이 가능합니다.
CMD ["python", "app.py"]