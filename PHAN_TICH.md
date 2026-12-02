# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sổ quỹ | Chọn `1` hoặc `2`. Với cách `2`, nhập số nguyên dương `k`. | Cách `1` in từng giao dịch theo thứ tự sổ, kèm số dư sau giao dịch đó. Cách `2` in tối đa `k` giao dịch, mới nhất trước. Nếu `k` lớn hơn số dòng, in toàn bộ sổ theo thứ tự mới nhất trước. | `k` rỗng, bằng 0, âm, có phần thập phân hoặc là chữ đều báo `Lỗi: Số giao dịch phải là số nguyên dương`. Số dư từng dòng của 40.000 giao dịch được tính trong dưới 1 giây. |
| 2. Ghi giao dịch | Loại `THU` hoặc `CHI`, chấp nhận chữ thường và khoảng trắng đầu cuối. Số tiền là số nguyên dương tính bằng đồng. | Thêm giao dịch vào cuối sổ, tự sinh mã kế tiếp và in `Đã ghi <mã>. Số dư: <tiền>`. Nếu chi đúng bằng số dư, giao dịch được ghi và số dư về `0đ`. | Loại sai báo `Lỗi: Loại giao dịch phải là THU hoặc CHI`. Số tiền `0`, `-5`, `1.5`, chữ hoặc bỏ trống báo `Lỗi: Số tiền phải là số nguyên dương`. Chi vượt quỹ báo `Lỗi: Không đủ tiền trong quỹ: số dư <tiền>`. Mọi giao dịch bị từ chối đều giữ nguyên sổ. |
| 3. Báo cáo | Chọn `1` hoặc `2`. | Cách `1` in `Tổng thu: <tiền> \| Tổng chi: <tiền> \| Số dư: <tiền>`. Cách `2` in tối đa ba khoản chi theo số tiền giảm dần. Các khoản bằng nhau giữ thứ tự trong sổ. Cả hai cách giữ nguyên sổ. | Nếu chọn cách `2` khi sổ chưa có khoản chi, in `Chưa có khoản chi nào.` |
| 4. Đo hiệu năng | Chọn `4`. Kích thước sổ giả lập là 20.000, 40.000 và 80.000 giao dịch. | In số giao dịch, thời gian trung bình của một lần tính số dư cuối (ms) và kích thước list sổ (byte). Hai dòng sau kèm hệ số thời gian so với dòng liền trước. | |
| 5. Thoát | Chọn `5`. | In `Chốt ca với số dư <tiền>. Tạm biệt!` rồi kết thúc. | |
| Lựa chọn menu | Menu chính nhận `1` đến `5`. Menu phụ nhận `1` hoặc `2`. | Thực hiện chức năng hoặc cách xem đã chọn. | Menu chính báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Menu phụ báo `Lựa chọn không hợp lệ.`. Sau thông báo, chương trình hiển thị lại menu chính. |

## 2. Luồng chương trình

1. Gọi `make_book()` để tạo bản sao sổ mẫu. Lấy `OPENING` làm số dư trước giao dịch đầu tiên.
2. In menu chính và đọc lựa chọn. Khi xem toàn bộ sổ, duyệt giao dịch theo thứ tự, cộng tiền thu hoặc trừ tiền chi vào số dư hiện tại. Lưu số dư sau từng giao dịch để in cùng dòng tương ứng. Khi xem gần đây, lấy tối đa `k` giao dịch từ cuối sổ và in theo thứ tự ngược.
3. Khi ghi giao dịch, chuẩn hóa loại, kiểm tra số tiền và đối chiếu số dư nếu là khoản chi. Chỉ sinh mã và thêm giao dịch sau khi kiểm tra thành công. Menu in kết quả ghi hoặc thông báo lỗi.
4. Khi báo cáo, cộng riêng tiền thu và tiền chi hoặc lọc các khoản chi, sắp xếp ổn định theo số tiền giảm dần rồi lấy tối đa ba khoản đầu. Khi đo hiệu năng, tạo từng sổ giả lập và đo thời gian gọi `balance()`.
5. In lại menu chính sau mỗi chức năng hoặc lựa chọn sai. Khi chọn `5`, tính số dư cuối, in lời chốt ca và kết thúc.

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng hoặc trừ với n giao dịch | Big-O thời gian | Với 40.000 giao dịch |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | `1 + 2 + ... + n = n(n + 1)/2` | `O(n²)` | 800.020.000 phép, ước tính khoảng 42 giây |
| Một lượt duyệt | `n` | `O(n)` | 40.000 phép, đo được trung bình 2,66 ms |

Ước tính 42 giây dùng thời gian 2,096680 ms của một lần tính số dư cuối trên 40.000 giao dịch, nhân với tỷ lệ số phép là `800.020.000 / 40.000 = 20.000,5`. Cách tính này giả định chi phí xử lý mỗi giao dịch xấp xỉ nhau giữa các lượt. Thời gian 2,66 ms là trung bình của 50 lần gọi `running_balances()` trên sổ giả lập 40.000 giao dịch, gồm cả việc tạo danh sách kết quả. Hai mốc chỉ xét phần tính toán, chưa tính thời gian in ra màn hình.

## 4. Số đo trên máy của bạn

Đo trên Python 3.12.10 (64 bit), Windows 11, CPU AMD Ryzen 9 270. Với mỗi kích thước, `timeit` đo 10 lần gọi `balance()` trên cùng một sổ đã tạo sẵn và lấy trung bình.

| n | Tính số dư cuối (ms) | `getsizeof` list sổ (byte) | Hệ số thời gian | Hệ số kích thước |
|---|---:|---:|---:|---:|
| 20.000 | 0,973350 | 173.016 | — | — |
| 40.000 | 2,096680 | 351.064 | 2,15× | 2,03× |
| 80.000 | 4,353220 | 711.960 | 2,08× | 2,03× |

Mỗi khi gấp đôi số giao dịch, thời gian đo và kích thước list ngoài đều tăng xấp xỉ gấp đôi. `sys.getsizeof(book)` chỉ tính đối tượng list ngoài và vùng lưu các tham chiếu của nó, gồm cả ô đã cấp phát dư. Kích thước của các list giao dịch con và các đối tượng bên trong chúng nằm ngoài số đo này.
