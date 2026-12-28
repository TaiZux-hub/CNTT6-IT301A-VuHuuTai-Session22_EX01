"""Giao diện dòng lệnh Tâm Anh Visit Lookup CLI."""

from lich_kham import (
    make_visits,
    normalize_doctor_code,
    normalize_patient_code,
    validate_time,
    find_visits,
    add_visit,
)


def print_menu():
    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")
    print("1. Xem lịch khám")
    print("2. Tra lượt khám của bác sĩ")
    print("3. Thêm lượt khám")
    print("4. Thoát")


def show_visits(visits):
    """In toàn bộ lịch, giữ vị trí bắt đầu từ 0."""
    for index, (doctor, time_text, patient) in enumerate(visits):
        print(f"{index}. {doctor} | {time_text} | {patient}")


def main():
    visits = make_visits()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_visits(visits)

        elif choice == "2":
            try:
                doctor = normalize_doctor_code(input("Mã bác sĩ: "))
                matches, start, end = find_visits(visits, doctor)
                if matches:
                    for index in range(start, end):
                        doctor_code, time_text, patient = visits[index]
                        print(
                            f"{index}. {doctor_code} | "
                            f"{time_text} | {patient}"
                        )
                    print(
                        f"{doctor}: {len(matches)} lượt khám, "
                        f"từ vị trí {start} đến {end - 1}"
                    )
                else:
                    print(
                        f"{doctor}: chưa có lượt khám "
                        f"(vị trí chèn {start})"
                    )
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                doctor = normalize_doctor_code(input("Mã bác sĩ: "))
                time_text = input("Giờ khám (HH:MM): ").strip()
                patient = normalize_patient_code(input("Mã bệnh nhân: "))
                position = add_visit(visits, doctor, time_text, patient)
                print(
                    f"Đã thêm {doctor} lúc {time_text} "
                    f"ở vị trí {position}"
                )
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print(f"Lịch có {len(visits)} lượt khám. Tạm biệt!")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 4.")

        print()


if __name__ == "__main__":
    main()
