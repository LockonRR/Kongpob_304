# service_a/grpc_server.py

import grpc
from concurrent import futures
import time

# Import the generated classes
import user_pb2_grpc
import user_pb2

# จำลองฐานข้อมูล (Mock Database)
# ในการใช้งานจริง ส่วนนี้ควรจะเป็นการเชื่อมต่อกับ Database จริงๆ เช่น MySQL หรือ MongoDB
# แต่ในที่นี้เราใช้ Dictionary ง่ายๆ เพื่อเก็บข้อมูล User โดยใช้ user_id เป็น key
USER_DB = {
    1: {"user_name": "Alice", "email": "alice@example.com", "is_active": True},
    2: {"user_name": "Bob", "email": "bob@example.com", "is_active": False},
    3: {"user_name": "Charlie", "email": "charlie@example.com", "is_active": True},
}


# สร้างคลาส Service ที่สืบทอดมาจากคลาสที่ gRPC generate ไว้
class UserServiceServicer(user_pb2_grpc.UserServiceServicer):

    # สร้างฟังก์ชัน GetUser ตามที่นิยามไว้ในไฟล์ user.proto
    # context ใช้สำหรับกำหนด status code หรือ metadata ที่จะส่งกลับไป
    def GetUser(self, request, context):
        # ดึงค่า user_id มาจาก request ที่ส่งเข้ามาผ่าน gRPC
        user_id = request.user_id
        
        # ค้นหาข้อมูล user ใน mock database ที่เตรียมไว้
        user = USER_DB.get(user_id)

        if user:
            return user_pb2.UserReply(
                user_name=user["user_name"],
                email=user["email"],
                is_active=user["is_active"]
            )
        else:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"User with ID {user_id} not found.")
            return user_pb2.UserReply()

# ฟังก์ชันสำหรับเริ่มรัน gRPC Server
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserServiceServicer(), server)

    server.add_insecure_port('[::]:50051')
    print("Starting gRPC server on port 50051...")
    server.start()
    server.wait_for_termination()