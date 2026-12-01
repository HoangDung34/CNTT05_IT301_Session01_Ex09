# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm                        | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ        | Trả về trong các bẫy                                                                    |
|----------------------------|------------------------|--------------------------|-----------------------------------------------------------------------------------------|
| `parse_hour(text)`         |         str            |   int (0–23)             |None                                                                                     |
| `count_by_hour(times)`     |iterable / list các str |(counts, invalid_count)   |invalid_count tăng theo dòng lỗi; rỗng -> ([0]*24, 0)                                    |
| `peak_hour_message(times)` |iterable / list các str |str thông báo giờ cao điểm|Hòa -> sớm hơn; < 10 -> 2 chữ số; rỗng/lỗi -> "Chưa có đơn hàng hợp lệ. Bỏ qua m dòng lỗi|

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

| Giờ | Số đơn |
|-----|--------|
|20   |   3    |
|08   |   2    |
|00   |   2    |

## 3. Các bước kiểm tra trong parse_hour
Kiểm tra text là str, dùng .strip()
Kiểm tra độ dài 5 và ký tự index 2 là :
Kiểm tra [:2] và [3:] là chữ số (.isdigit())
Ép int, kiểm tra 0 <= hour <= 23 và 0 <= minute <= 59; hợp lệ trả hour, sai trả None

Kiểm tra độ dài và : trước giúp tránh IndexError, cắt lệch vị trí và loại sớm chuỗi sai mẫu trước khi ép kiểu
## 4. Mã giả của peak_hour_message
counts, invalid_count = count_by_hour(times)
best_hour = -1
max_orders = 0

for hour from 0 to 23:
    if counts[hour] > max_orders:   # '>' giữ giờ sớm hơn khi bằng nhau
        max_orders = counts[hour]
        best_hour = hour

if best_hour == -1 or max_orders == 0:
    return "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."

return "Giờ cao điểm: " + format_2d(best_hour) + ":00 - " + format_2d(best_hour) + ":59 (" + max_orders + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."

Dùng > thay vì >= khi duyệt hour tăng dần từ 0 đến 23 giúp chọn giờ sớm hơn khi bằng nhau
## 5. Độ phức tạp

| Hàm                 | Thời gian | Bộ nhớ phụ |
|---------------------|-----------|------------|
| `parse_hour`        |  o(1)     |    o(1)    |
| `count_by_hour`     |  o(n)     |    o(1)    |
| `peak_hour_message` |  o(n)     |    o(1)    |

So với cách lưu tất cả các giờ rồi sắp xếp: Lưu + sắp xếp: O(n log n) thời gian, O(n) bộ nhớ phụ 24 ô đếm: O(n) thời gian, O(1) bộ nhớ phụ

## 6. Thêm khung giờ vắng nhất
Quét thêm hour 0..23 trên counts, tìm min của counts[hour] > 0 (dùng < giữ giờ sớm hơn). Độ phức tạp vẫn O(n) thời gian, O(1) bộ nhớ phụ