# service_a/main.py
# นี่คือจุดเริ่มต้นการทำงานของ Service A
# ไฟล์นี้จะทำหน้าที่รันทั้ง FastAPI web server และ gRPC server ไปพร้อมๆ กัน

import threading # ใช้ threading เพื่อแยกการทำงานของ gRPC server ไปไว้อีก thread หนึ่ง ไม่ให้บล็อคการทำงานหลักของ FastAPI

import uvicorn
from fastapi import FastAPI

from grpc_server import serve  # นำเข้าฟังก์ชัน serve จากไฟล์ grpc_server.py

# สร้างตัวแอป FastAPI
app = FastAPI()

# สร้าง endpoint แบบ GET ที่ root URL ("/")
# ใช้สำหรับตรวจสอบสถานะ (Health Check) ว่าเซิร์ฟเวอร์ยังทำงานอยู่ปกติหรือไม่
@app.get("/")
def read_root():
    # ส่งค่าตอบกลับเป็น JSON เพื่อยืนยันว่า Service A กำลังทำงานอยู่
    return {"message": "FastAPI is running alongside gRPC server!"}

# ฟังก์ชันสำหรับเริ่มรัน gRPC server ใน Thread แยกต่างหาก
def start_grpc_server():
    serve()

if __name__ == "__main__":
    # เริ่ม gRPC server ใน Background thread (daemon=True หมายถึงถ้า main โปรแกรมปิด thread นี้จะปิดตาม)
    grpc_thread = threading.Thread(target=start_grpc_server, daemon=True)
    grpc_thread.start()

    # เริ่มรัน FastAPI server
    uvicorn.run(app, host="0.0.0.0", port=6767)