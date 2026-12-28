# PHÂN TÍCH – TÂM ANH VISIT LOOKUP CLI

## 1. Dữ liệu và quy tắc

Mỗi lượt khám là một tuple `(mã_bác_sĩ, giờ, mã_bệnh_nhân)`. Danh sách luôn được sắp tăng dần theo `(mã bác sĩ, giờ)`. Mã được chuẩn hóa thành chữ in hoa trước khi xử lý.

- Mã bác sĩ: `BS` và đúng 3 chữ số.
- Mã bệnh nhân: `BN` và đúng 4 chữ số.
- Giờ khám: `HH:MM`, từ 07:00 đến 17:00.
- Một bác sĩ không được có hai lượt khám trùng giờ.

## 2. Input/Output của từng chức năng

### Chức năng 1 – Xem lịch khám

- Input: lựa chọn menu `1`.
- Output: in toàn bộ lượt khám theo thứ tự hiện tại; vị trí bắt đầu từ 0.
- Lịch rỗng: không có dòng lượt khám nào.

### Chức năng 2 – Tra lượt khám

- Input: lựa chọn `2`, sau đó nhập mã bác sĩ.
- Input hợp lệ và có lịch: in tất cả lượt của bác sĩ, kèm vị trí gốc trong danh sách; in số lượt và vị trí đầu/cuối.
- Input hợp lệ nhưng chưa có lịch: in vị trí chèn, tức vị trí đầu tiên có mã bác sĩ lớn hơn mã cần tìm.
- Input sai định dạng: in `Lỗi:` cùng thông báo kiểm tra mã.

Các trường hợp biên:
- `BS101` ở đầu lịch: khoảng chỉ số `[0, 2)`, có 2 lượt.
- `BS112` ở cuối lịch: khoảng `[6, 8)`, có 2 lượt; vị trí sau cuối là 8.
- `BS105` ở giữa: khoảng rỗng `[5, 5)`, vị trí chèn 5.
- `BS100` nhỏ hơn mọi mã: vị trí chèn 0.
- `BS120` lớn hơn mọi mã: vị trí chèn `len(visits)`.
- Lịch rỗng: cả hai hàm trả về 0.

### Chức năng 3 – Thêm lượt khám

- Input: lựa chọn `3`, mã bác sĩ, giờ khám, mã bệnh nhân.
- Thành công: chèn đúng thứ tự `(mã bác sĩ, giờ)` và in vị trí được chèn.
- Mã bác sĩ, giờ hoặc mã bệnh nhân sai: không thay đổi lịch, in lỗi tương ứng.
- Trùng giờ trong cùng nhóm bác sĩ: không thêm, in `Bác sĩ <mã> đã có lịch lúc <giờ>`.
- Giờ sớm nhất, muộn nhất hoặc ở giữa nhóm: đều chèn vào đúng vị trí.

### Chức năng 4 – Thoát

- Input: lựa chọn `4`.
- Output: in tổng số lượt hiện có và kết thúc chương trình.

Lựa chọn menu ngoài `1`–`4` được báo lỗi và chương trình tiếp tục.

## 3. Hai thuật toán tìm kiếm nhị phân

Cả hai hàm dùng đoạn tìm kiếm nửa mở `[lo, hi)`, ban đầu `lo = 0`, `hi = len(visits)`. Mỗi vòng lặp tính `mid = (lo + hi) // 2`.

### `first_position(visits, doctor_code)`

Mục tiêu: tìm vị trí đầu tiên có mã bác sĩ **lớn hơn hoặc bằng** mã cần tìm.

1. Nếu `visits[mid][0] >= doctor_code`, đáp án có thể ở `mid` hoặc bên trái, nên đặt `hi = mid`.
2. Ngược lại, đáp án phải ở bên phải, đặt `lo = mid + 1`.
3. Khi `lo == hi`, trả về `lo`.

### `after_last(visits, doctor_code)`

Mục tiêu: tìm vị trí đầu tiên có mã bác sĩ **lớn hơn** mã cần tìm.

Các bước giống hàm trên, chỉ khác đúng toán tử:
- `first_position`: dùng `>=`.
- `after_last`: dùng `>`.

Nếu không có mã lớn hơn, kết quả là `len(visits)`.

### Chạy tay với BS104

Dữ liệu có 8 phần tử, mã theo chỉ số:
`0: BS101, 1: BS101, 2: BS104, 3: BS104, 4: BS104, 5: BS108, 6: BS112, 7: BS112`.

**Hàm `first_position` với BS104:**

| Vòng | lo | hi | mid | Mã tại mid | So sánh | Cập nhật |
|---|---:|---:|---:|---|---|---|
| 1 | 0 | 8 | 4 | BS104 | BS104 >= BS104 | hi = 4 |
| 2 | 0 | 4 | 2 | BS104 | BS104 >= BS104 | hi = 2 |
| 3 | 0 | 2 | 1 | BS101 | BS101 < BS104 | lo = 2 |

Kết thúc: `lo = hi = 2`. Vị trí đầu tiên là **2**.

**Hàm `after_last` với BS104:**

| Vòng | lo | hi | mid | Mã tại mid | So sánh | Cập nhật |
|---|---:|---:|---:|---|---|---|
| 1 | 0 | 8 | 4 | BS104 | BS104 > BS104 sai | lo = 5 |
| 2 | 5 | 8 | 6 | BS112 | BS112 > BS104 | hi = 6 |
| 3 | 5 | 6 | 5 | BS108 | BS108 > BS104 | hi = 5 |

Kết thúc: `lo = hi = 5`. Vị trí ngay sau lượt cuối là **5**. Số lượt là `5 - 2 = 3`, các vị trí 2, 3, 4.

### Chạy tay với BS105

**`first_position`:**

| Vòng | lo | hi | mid | Mã tại mid | So sánh | Cập nhật |
|---|---:|---:|---:|---|---|---|
| 1 | 0 | 8 | 4 | BS104 | BS104 >= BS105 sai | lo = 5 |
| 2 | 5 | 8 | 6 | BS112 | BS112 >= BS105 | hi = 6 |
| 3 | 5 | 6 | 5 | BS108 | BS108 >= BS105 | hi = 5 |

Kết quả: **5**.

**`after_last`:**

| Vòng | lo | hi | mid | Mã tại mid | So sánh | Cập nhật |
|---|---:|---:|---:|---|---|---|
| 1 | 0 | 8 | 4 | BS104 | BS104 > BS105 sai | lo = 5 |
| 2 | 5 | 8 | 6 | BS112 | BS112 > BS105 | hi = 6 |
| 3 | 5 | 6 | 5 | BS108 | BS108 > BS105 | hi = 5 |

Kết quả: **5**. Hai vị trí bằng nhau nên BS105 chưa có lượt khám; vị trí chèn là 5.

## 4. Vì sao không tìm thấy một lượt rồi quét hai phía?

Nếu tìm một lượt bất kỳ rồi đi ngược và đi xuôi, với bác sĩ có `k` lượt phải kiểm tra thêm tối đa `k` phần tử, tức O(log n + k) nếu bước tìm ban đầu là nhị phân. Nếu tìm tuyến tính từ đầu thì O(n). Cách quét dễ bỏ sót lượt đầu/cuối khi điều kiện dừng hoặc cập nhật chỉ số sai; đồng thời phải xử lý riêng hai hướng.

Hai lần tìm kiếm nhị phân xác định trực tiếp hai biên của nhóm, không phụ thuộc việc gặp phần tử nào trước. Độ phức tạp là O(log n) cho mỗi lần, tổng vẫn O(log n), không duyệt toàn bộ lịch.

## 5. Cách thêm lượt khám và Big-O

Sau khi chuẩn hóa/kiểm tra dữ liệu:
1. Dùng `first_position` và `after_last` để lấy đoạn của bác sĩ `[start, end)`.
2. Tìm nhị phân trong đoạn này vị trí đầu tiên có giờ `>=` giờ mới.
3. Nếu giờ tại vị trí đó bằng giờ mới, báo trùng lịch.
4. Nếu không trùng, chèn tuple tại vị trí tìm được.

Chi phí:
- Tìm hai biên bác sĩ: O(log n).
- Tìm vị trí theo giờ trong nhóm: O(log k), với `k` là số lượt của bác sĩ.
- Chèn vào Python list: O(n) do các phần tử phía sau có thể phải dịch chuyển.
- Tổng thời gian thêm: O(n) trong trường hợp xấu nhất; phần tìm vị trí là O(log n).
- Bộ nhớ phụ của tìm kiếm: O(1).
