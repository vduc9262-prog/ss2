from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"}
]

@app.get("/students")
def get_students():
    return students

# phân tích lỗi:
# câu 1 /student
# câu 2 Vì chỉ khai báo /student, không có /students.
# câu 3 Vì /student là số ít, không phù hợp để trả về danh sách sinh viên.
# câu 4 Vì students[0] chỉ trả về sinh viên đầu tiên, không phải toàn bộ danh sách
# câu 5 / students


