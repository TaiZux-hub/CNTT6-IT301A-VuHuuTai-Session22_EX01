"""Các hàm xử lý lịch khám Tâm Anh."""

import re


def make_visits():
    """Tạo lịch mẫu gồm 8 lượt đã được sắp theo mã bác sĩ và giờ."""
    return [
        ("BS101", "08:00", "BN2001"),
        ("BS101", "09:30", "BN2005"),
        ("BS104", "08:30", "BN2002"),
        ("BS104", "10:00", "BN2006"),
        ("BS104", "14:00", "BN2009"),
        ("BS108", "07:30", "BN2003"),
        ("BS112", "08:00", "BN2004"),
        ("BS112", "13:30", "BN2008"),
    ]


def check_time(time_text):
    """Kiểm tra giờ khám dạng HH:MM trong khoảng 07:00–17:00."""
    if not isinstance(time_text, str):
        return False
    if not re.fullmatch(r"\d{2}:\d{2}", time_text):
        return False
    hour, minute = map(int, time_text.split(":"))
    return 7 <= hour <= 17 and 0 <= minute <= 59


def normalize_doctor_code(doctor_code):
    """Chuẩn hóa và kiểm tra mã bác sĩ."""
    code = str(doctor_code).strip().upper()
    if not re.fullmatch(r"BS\d{3}", code):
        raise ValueError("Mã bác sĩ phải có dạng BS và 3 chữ số")
    return code


def normalize_patient_code(patient_code):
    """Chuẩn hóa và kiểm tra mã bệnh nhân."""
    code = str(patient_code).strip().upper()
    if not re.fullmatch(r"BN\d{4}", code):
        raise ValueError("Mã bệnh nhân phải có dạng BN và 4 chữ số")
    return code


def validate_time(time_text):
    """Kiểm tra giờ và phát sinh thông báo lỗi đúng yêu cầu."""
    value = str(time_text).strip()
    if not check_time(value):
        raise ValueError("Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00")
    return value


def first_position(visits, doctor_code):
    """Trả về vị trí đầu tiên có mã bác sĩ >= doctor_code."""
    lo = 0
    hi = len(visits)
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] >= doctor_code:
            hi = mid
        else:
            lo = mid + 1
    return lo


def after_last(visits, doctor_code):
    """Trả về vị trí đầu tiên có mã bác sĩ > doctor_code."""
    lo = 0
    hi = len(visits)
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] > doctor_code:
            hi = mid
        else:
            lo = mid + 1
    return lo


def find_visits(visits, doctor_code):
    """Trả về (các lượt khám, vị trí đầu, vị trí sau cuối)."""
    code = normalize_doctor_code(doctor_code)
    start = first_position(visits, code)
    end = after_last(visits, code)
    return visits[start:end], start, end


def add_visit(visits, doctor_code, time_text, patient_code):
    """Kiểm tra và chèn lượt khám đúng thứ tự (mã bác sĩ, giờ)."""
    code = normalize_doctor_code(doctor_code)
    time_value = validate_time(time_text)
    patient = normalize_patient_code(patient_code)

    start = first_position(visits, code)
    end = after_last(visits, code)

    # Tìm nhị phân vị trí đầu tiên có giờ >= giờ mới trong nhóm bác sĩ.
    lo = start
    hi = end
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][1] >= time_value:
            hi = mid
        else:
            lo = mid + 1
    insert_at = lo

    # Nếu giờ tại vị trí chèn bằng giờ mới thì bác sĩ đã có lịch giờ đó.
    if insert_at < end and visits[insert_at][1] == time_value:
        raise ValueError(f"Bác sĩ {code} đã có lịch lúc {time_value}")

    visits.insert(insert_at, (code, time_value, patient))
    return insert_at
