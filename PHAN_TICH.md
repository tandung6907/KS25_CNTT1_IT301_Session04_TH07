# Phân tích và thiết kế: đổi tiền Tết Vietcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả / trường hợp sai |
|---|---|---|
| Ít tờ nhất | Số nguyên từ 10.000đ đến 3.000.000đ, là bội của 10.000đ | In các mệnh giá có số tờ lớn hơn 0 và lưu số tiền vào lịch sử. |
| Đếm số cách | Chọn giải pháp 1 hoặc 2, rồi nhập số tiền hợp lệ | `Có <k> cách đổi <tiền>.`; chọn sai in `Lựa chọn không hợp lệ.` |
| Lịch sử phiên | Không cần nhập | In từng lượt đổi; chưa có lượt thì in `Chưa có lượt đổi nào.` |
| Đo hai giải pháp | Không cần nhập | In thời gian chạy với 500.000đ, 1.000.000đ, 1.500.000đ. |
| Thoát | Chọn 5 | In `Chúc mừng năm mới! Hẹn gặp lại.` |

Số tiền không phải số nguyên, không phải bội của 10.000đ, nhỏ hơn 10.000đ hoặc lớn hơn 3.000.000đ đều in: `Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ`. Menu chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

Các trường hợp biên: 10.000đ có 1 cách; 20.000đ có 2 cách; 30.000đ có 3 cách, không nhân thêm cách do thứ tự đưa tờ. 3.000.000đ có 393.119 cách.

## 2. Luồng chương trình

1. In menu và nhận lựa chọn; lựa chọn sai báo lỗi rồi hiện lại menu.
2. Với chức năng 1 hoặc 2, đọc và kiểm tra số tiền; dữ liệu sai báo lỗi, không dừng chương trình.
3. Chức năng 1 tính phương án ít tờ và lưu lịch sử; chức năng 2 chạy giải pháp được chọn.
4. Chức năng 3 in lịch sử; chức năng 4 đo và in bảng; chức năng 5 kết thúc.

## 3. Hai giải pháp đếm số cách đổi

### Giải pháp 1 (cây lời gọi với 50.000đ)

Gọi `F(t, i)` là số cách đổi `t` bằng mệnh giá từ vị trí `i`. Mỗi lời gọi chọn một trong hai nhánh: dùng thêm một tờ hiện tại `F(t - mệnh_giá, i)`, hoặc bỏ mệnh giá đó `F(t, i + 1)`. Nếu `t = 0`, có một cách; nếu `t < 0` hoặc hết mệnh giá, không có cách.

```text
F(50, 0)
├─ F(0, 0) + F(50, 1)
│               └─ ... └─ F(50, 3)
│                          ├─ F(0, 3)
│                          └─ F(50, 4)
│                             ├─ F(30, 4) ── ... ── F(10, 5)
│                             └─ F(50, 5) ── ... ── F(10, 5)
```

Đơn vị trong cây là 10.000đ; `F(10, 5)` được gọi lại ở nhiều nhánh. Các trạng thái con lặp lại khiến đệ quy tính lại nhiều lần. Mã giả:

```text
đếm(t, i):
    nếu t = 0: trả 1
    nếu t < 0 hoặc i hết mệnh giá: trả 0
    trả đếm(t - mệnh_giá[i], i) + đếm(t, i + 1)
```

### Giải pháp 2

Dùng quy hoạch động từ nhỏ đến lớn: `dp[x]` là số cách tạo tổng `x`. Với từng mệnh giá, cập nhật `dp[x] += dp[x - mệnh_giá]` theo chiều tăng để cho phép dùng nhiều tờ cùng mệnh giá. Không đếm thứ tự đưa tờ.

```text
dp[0] = 1
với từng mệnh giá:
    với tổng từ mệnh giá đến số tiền:
        dp[tổng] += dp[tổng - mệnh giá]
trả dp[số tiền]
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (số đo) | Chậm hơn; 1.500.000đ khoảng 122,06 ms | Nhanh; 1.500.000đ khoảng 0,05 ms |
| Bộ nhớ phụ | Ngăn xếp đệ quy, theo độ sâu | Mảng `dp`, O(số tiền / 10.000) |
| Độ sâu đệ quy | Tối đa khoảng 306 lời gọi với giới hạn đề bài | Không đệ quy |
| Độ dễ đọc | Thể hiện trực tiếp hai lựa chọn, nhưng nhiều lời gọi lặp | Bảng quy hoạch động, cần hiểu cách cập nhật |
| Phù hợp quầy đổi tiền | Dễ minh họa, không phù hợp đếm số tiền lớn | Phù hợp vì nhanh và ổn định với 3.000.000đ |

Python 3.14.6, Windows:

| Số tiền | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|
| 500.000đ | 1,13 | 0,02 |
| 1.000.000đ | 18,83 | 0,03 |
| 1.500.000đ | 122,06 | 0,05 |

Lựa chọn và lý do: chọn giải pháp 2 cho chức năng đếm tại quầy vì thời gian tăng ít và xử lý 3.000.000đ trong giới hạn 1 giây. Giải pháp 1 được giữ để đối chiếu cách đệ quy và minh họa các trạng thái lặp lại. Thời gian đo có thể thay đổi theo máy.
