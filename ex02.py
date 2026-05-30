transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

result = transaction.strip()

parts = result.split("|")

student_name = parts[0].title().strip()
course_code = parts[1].strip()
amount = parts[2].strip()
status = parts[3].upper().strip()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print(f"Số tiền: {int(amount):,} VND")
print("Trạng thái:", status)
