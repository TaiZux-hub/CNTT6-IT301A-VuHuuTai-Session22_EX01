"""Kiểm tra tự động các chức năng và luồng menu."""

import subprocess
import sys

from lich_kham import (
    make_visits,
    first_position,
    after_last,
    find_visits,
    add_visit,
)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def test_binary_search():
    visits = make_visits()
    check(first_position(visits, "BS104") == 2, "first BS104")
    check(after_last(visits, "BS104") == 5, "after BS104")
    check(first_position(visits, "BS105") == 5, "insert BS105")
    check(after_last(visits, "BS105") == 5, "after missing BS105")
    check(first_position(visits, "BS100") == 0, "before first")
    check(after_last(visits, "BS120") == 8, "after last")
    check(first_position([], "BS104") == 0, "empty first")
    check(after_last([], "BS104") == 0, "empty after")


def test_lookup():
    visits = make_visits()
    matches, start, end = find_visits(visits, "bs104")
    check(len(matches) == 3 and start == 2 and end == 5, "lookup BS104")
    matches, start, end = find_visits(visits, "BS105")
    check(matches == [] and start == end == 5, "lookup missing")


def test_add_visit():
    visits = make_visits()
    position = add_visit(visits, "bs104", "09:00", "bn2999")
    check(position == 3, "insert middle")
    check(visits[3] == ("BS104", "09:00", "BN2999"), "inserted tuple")
    original = visits.copy()
    try:
        add_visit(visits, "BS104", "09:00", "BN3000")
    except ValueError as error:
        check(str(error) == "Bác sĩ BS104 đã có lịch lúc 09:00", "duplicate message")
    else:
        raise AssertionError("duplicate time must fail")
    check(visits == original, "duplicate must not change data")

    add_visit(visits, "BS100", "07:00", "BN3001")
    check(visits[0][0] == "BS100", "insert before all")
    add_visit(visits, "BS120", "17:00", "BN3002")
    check(visits[-1][0] == "BS120", "insert after all")


def test_menu():
    # Bao gồm tra cứu có/không có, dữ liệu sai, thêm thành công,
    # thêm trùng giờ, lựa chọn menu sai và thoát.
    user_input = "\n".join([
        "2", "BS104",
        "2", "BS105",
        "2", "ABC",
        "3", "BS104", "09:00", "BN2999",
        "3", "BS104", "09:00", "BN3000",
        "3", "BS10",
        "3", "BS101", "18:00", "BN3001",
        "3", "BS101", "08:00", "BN30",
        "9",
        "4",
        "",
    ])
    result = subprocess.run(
        [sys.executable, "main.py"],
        input=user_input,
        text=True,
        capture_output=True,
        timeout=5,
        check=False,
    )
    output = result.stdout
    check(result.returncode == 0, "main.py exits normally")
    expected = [
        "BS104: 3 lượt khám, từ vị trí 2 đến 4",
        "BS105: chưa có lượt khám (vị trí chèn 5)",
        "Lỗi: Mã bác sĩ phải có dạng BS và 3 chữ số",
        "Đã thêm BS104 lúc 09:00 ở vị trí 3",
        "Lỗi: Bác sĩ BS104 đã có lịch lúc 09:00",
        "Lỗi: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00",
        "Lỗi: Mã bệnh nhân phải có dạng BN và 4 chữ số",
        "Lỗi: Vui lòng chọn chức năng từ 1 đến 4.",
        "Lịch có 9 lượt khám. Tạm biệt!",
    ]
    for item in expected:
        check(item in output, f"missing output: {item}")


def main():
    tests = [
        ("Tìm kiếm nhị phân", test_binary_search),
        ("Tra cứu bác sĩ", test_lookup),
        ("Thêm lượt khám", test_add_visit),
        ("Chương trình menu", test_menu),
    ]
    for name, test in tests:
        test()
        print(f"[ĐẠT] {name}")
    print("Đã hoàn thành 4/4 mục kiểm tra.")


if __name__ == "__main__":
    main()
