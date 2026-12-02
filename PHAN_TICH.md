# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

Kho lưu mỗi đầu sách dưới dạng `[mã, tên, tồn, giá]`. Các hàm nghiệp vụ nhận dữ liệu qua tham số và trả kết quả hoặc phát sinh `ValueError`; chỉ `main.py` đọc và in dữ liệu.

| Chức năng | Input | Output khi thành công | Bẫy dữ liệu và kết quả |
|---|---|---|---|
| Xem kho | Danh sách kho | Một dòng cho mỗi sách, sau đó tổng số đầu sách, tổng số cuốn và tổng giá trị tồn. | Kho rỗng: `Kho sách đang trống.` |
| Nhập sách | Mã; nếu đã có thì số lượng nhập thêm; nếu là mã mới thì tên, giá, số lượng | Sách có sẵn: `Mã đã có: <tên> (tồn <n>).` rồi `Đã cộng thêm sách. Tồn mới: <n>.`; sách mới: `Đã thêm sách mới <mã>. Kho có <n> đầu sách.` | Mã trống: `Lỗi: Mã sách không được để trống`; mã mới nhưng tên trống: `Lỗi: Tên sách không được để trống`; mã đã có nhưng đi vào hàm thêm: `Lỗi: Mã sách <MÃ> đã có trong kho`; giá/số lượng không phải số nguyên dương (kể cả `0`, số âm, số thập phân, chữ, rỗng): `Lỗi: Giá bán phải là số nguyên dương` hoặc `Lỗi: Số lượng phải là số nguyên dương`. Kho không đổi khi dữ liệu sai. |
| Bán sách | Mã và số lượng bán | `Đã bán. <tên> còn <n> cuốn.`; bán hết thì tồn bằng `0`. | Mã không tồn tại: `Lỗi: Mã sách <MÃ> không có trong kho`; số lượng sai: `Lỗi: Số lượng phải là số nguyên dương`; bán vượt tồn: `Lỗi: Không đủ sách: còn <n> cuốn`. Khi lỗi, tồn giữ nguyên. |
| Top 3 | Danh sách kho | `Top 3 sách tồn nhiều nhất:` và tối đa ba sách, tồn cao hơn đứng trước; bằng tồn thì giữ thứ tự kho. | Kho rỗng: `Kho sách đang trống.` |
| Menu | Lựa chọn dạng chuỗi | Gọi chức năng `1`–`4`, hoặc in lời chào khi chọn `5`. | Mọi lựa chọn khác, kể cả rỗng/chữ: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại. |

Mã sách được bỏ khoảng trắng đầu/cuối và so sánh không phân biệt hoa thường. Mã sách mới được lưu dạng chữ hoa; tên được bỏ khoảng trắng đầu/cuối. Các trường số chỉ chấp nhận số nguyên dương.

## 2. Luồng chương trình

1. Tạo kho mới từ dữ liệu mẫu, hiển thị menu và đọc lựa chọn.
2. Với `1`, in từng sách theo thứ tự kho và tính tổng. Với `4`, lấy top 3 mà không sửa thứ tự kho.
3. Với `2`, đọc mã. Nếu mã tồn tại, chỉ đọc số lượng và cộng tồn sau khi kiểm tra hợp lệ. Nếu mã mới, lần lượt kiểm tra mã, tên, giá, số lượng; chỉ thêm vào kho khi mọi dữ liệu hợp lệ.
4. Với `3`, tìm mã trước, kiểm tra số lượng dương và đủ tồn rồi mới trừ kho. Vì vậy lỗi không để lại thay đổi một phần.
5. Với lựa chọn ngoài `1`–`5`, in thông báo lỗi và quay lại đầu vòng lặp. Với `5`, in lời chào và kết thúc.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Không sắp xếp trực tiếp `books`, vì thao tác đó thay đổi thứ tự nhập ban đầu và làm ảnh hưởng các chức năng khác vốn phải giữ nguyên thứ tự kho. `top_stock` dùng `sorted` tạo một danh sách mới, sắp xếp theo tồn giảm dần. Sắp xếp ổn định nên các sách bằng tồn giữ nguyên thứ tự tương đối; sau đó chỉ trả tối đa `k` phần tử.

Với `n` đầu sách, danh sách sắp xếp phụ tốn `O(n)` bộ nhớ. Đây là bộ nhớ phụ tiệm cận tuyến tính theo `n`.

## 4. Big-O

| Chức năng / hàm | Big-O thời gian | Lý do |
|---|---:|---|
| Tổng hợp kho (`stock_summary`) | `O(n)` | Duyệt kho để cộng số lượng và giá trị tồn. |
| Tìm mã (`find_book`) | `O(n)` | Trường hợp xấu nhất phải kiểm tra mọi đầu sách. |
| Nhập thêm sách có sẵn (`add_stock`) | `O(1)` | Kiểm tra chuỗi số và cập nhật một trường tồn; bỏ qua độ dài chuỗi nhập. |
| Thêm sách mới (`add_book`) | `O(n)` | Kiểm tra mã trùng bằng tìm kiếm tuyến tính; thêm cuối danh sách là `O(1)` trung bình. |
| Bán sách (`sell_book`) | `O(n)` | Tìm mã tuyến tính; cập nhật tồn là `O(1)`. |
| Top 3 (`top_stock`) | `O(n log n)` | Sắp xếp bản sao toàn bộ kho rồi lấy tối đa `k` sách. |
