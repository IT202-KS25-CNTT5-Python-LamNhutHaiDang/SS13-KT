employee_list = [
    {
        "id": 101,
        "name": "Nguyen Van A",
        "salary": 5000.00
    },
    {
        "id": 102,
        "name": "Nguyen Van B",
        "salary": 6000.00
    },
    {
        "id": 103,
        "name": "Nguyen Van C",
        "salary": 7000.00
    }
]

while True:
    print("=" * 50)
    print("QUẢN LÝ NHÂN SỰ - STAFF MANAGER".center(50))
    print("=" * 50)
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Xóa nhân viên khỏi hệ thống")
    print("4. Thoát chương trình")
    print("=" * 50)

    choice = input("Vui lòng nhập lựa chọn của bạn (1-4): ")

    if choice not in ["1", "2", "3", "4"]:
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    match choice:

        case 1:
            while True:
                name = input("Nhập tên nhân viên: ").strip()

                if not name:
                    print("Tên nhân viên không được để trống!").strip()
                    continue

                salary = input("Nhập lương nhân viên: ").strip()

                if not salary:
                    print("Lương nhân viên không được để trống!")
                    continue

                salary_check = salary.replace(".", "", 1)

                if not salary_check.isdigit():
                    print("Lương không hợp lệ!")
                    continue

                salary = float(salary)

                if salary < 0:
                    print("Lương không hợp lệ!")
                    continue
                break

            employee = {
                "id": employee_list[-1]["id"] + 1 if employee_list else 101,
                "name": name,
                "salary": salary
            }
                

            employee_list.append(employee)

            print("Thêm nhân viên thành công!")
            print("ID nhân viên:", employee["id"])

        case 2:
            if not employee_list:
                print("Danh sách nhân viên đang trống!")
                continue

            print("\nDANH SÁCH NHÂN VIÊN")
            print(f"{'ID':<10}{'Tên':<25}{'Lương':<15}")

            for employee in employee_list:
                print(
                    f"{employee['id']:<10}"
                    f"{employee['name']:<25}"
                    f"{employee['salary']:,.2f}"
                )

        case 3:
            while True:
                input_id = input("Nhập ID nhân viên cần xóa: ").strip()

                if not input_id:
                    print("ID không được để trống!")
                    continue

                if not input_id.isdigit():
                    print("ID phải là số!")
                    continue
                break

            input_id = int(input_id)

            found_employee = None

            for employee in employee_list:
                if employee["id"] == input_id:
                    found_employee = employee
                    break

            if found_employee:
                employee_list.remove(found_employee)
                print("Xóa thành công nhân viên ID:", input_id)
            else:
                print("Không tìm thấy nhân viên có ID:", input_id)

        case 4:
            print("Chương trình kết thúc!")
            break