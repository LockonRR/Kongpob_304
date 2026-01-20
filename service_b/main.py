from fastapi import FastAPI, HTTPException
from grpc_client import get_user_info

app = FastAPI()

# กำหนด Endpoint แบบ GET เพื่อดึงข้อมูล User ตาม ID
# Endpoint นี้ทำหน้าที่เป็น Client ที่รับมาแล้วส่งต่อ (Proxy) ไปยัง Service A ด้วย gRPC
@app.get("/user/{user_id}")
def read_user(user_id: int):
    # เรียกใช้ฟังก์ชันตัวช่วย (Helper function) เพื่อคุยกับ Service A ผ่าน gRPC
    user_info = get_user_info(user_id)

    # ตรวจสอบว่ามี error ส่งกลับมาใน Dictionary หรือไม่
    if "error" in user_info:
        # ถ้ามี error (เช่น หา User ไม่เจอ) ให้ส่ง HTTP 404 Exception กลับไปที่ Client
        raise HTTPException(status_code=404, detail=user_info["error"])
    
    # ถ้าสำเร็จ ให้ส่งข้อมูล User กลับไปเป็น JSON
    return user_info

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)