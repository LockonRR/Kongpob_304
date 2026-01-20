import grpc

import user_pb2
import user_pb2_grpc

import os

# ฟังก์ชันสำหรับดึงข้อมูล User จาก Service A โดยใช้ gRPC
# ช่วยซ่อนความซับซ้อนของ gRPC ออกจากโค้ดหลักของ FastAPI 
def get_user_info(user_id: int):
    # สร้างการเชื่อมต่อกับ gRPC server (Service A)
    # เราใช้ environment variable ชื่อ 'SERVICE_A_GRPC_HOST' เพื่อให้สามารถปรับเปลี่ยนค่าได้
    # ค่า Default คือ 'localhost:50051' สำหรับรันทดสอบในเครื่องตัวเอง (Local)
    # แต่ถ้าใน Docker Compose เราจะกำหนดเป็น 'service_a:50051'
    target = os.getenv("SERVICE_A_GRPC_HOST", "localhost:50051")
    
    # ใช้ insecure_channel (ไม่มีการเข้ารหัส SSL/TLS) เพื่อความง่ายในการทดสอบ
    with grpc.insecure_channel(target) as channel:
        # สร้าง Stub (Client object) สำหรับเรียกใช้ UserService (เปรียบเสมือนตัวแทนฝั่ง Server)
        stub = user_pb2_grpc.UserServiceStub(channel)
        
        # สร้าง object UserRequest ตามที่กำหนดไว้ในไฟล์ .proto
        request = user_pb2.UserRequest(user_id=user_id)
        try:
            response = stub.GetUser(request)
            return {
                "user_name": response.user_name,
                "email": response.email,
                "is_active": response.is_active
            }
        except grpc.RpcError as e:
            return {"error": e.details()}   