from fastapi import FastAPI

app = FastAPI()


@app.get("/students")
def get_students():
    return {"students": ["An","Binh","Cuong"]
}

# Khi gọi GET /getStudents, FastAPI ánh xạ endpoint tới hàm get_students() và trả về kết quả của hàm cho client.
# FastAPI không nên trả về string vì API JSON cần trả về dữ liệu có cấu trúc (list, dict, object) để client dễ xử lý và parse.
# Endpoint /getStudents không đúng chuẩn RESTful, nên dùng danh từ số nhiều như /students thay vì động từ get.