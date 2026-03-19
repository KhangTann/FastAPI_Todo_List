from fastapi import FastAPI
from typing import Dict

# Khởi tạo ứng dụng FastAPI
app = FastAPI()


# Endpoint kiểm tra trạng thái hệ thống
@app.get("/health", response_model=Dict[str, str])
def health_check():
    return {"status": "ok"}


# Endpoint trang chủ
@app.get("/", response_model=Dict[str, str])
def root():
    return {"message": "Welcome to To-Do API"}