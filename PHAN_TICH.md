# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** *(Điền họ tên của bạn)*
- **Lớp:** *(Điền tên lớp của bạn)*
- **Link repository:** *(Điền link repository khi nộp bài)*
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** 12th Gen Intel(R) Core(TM) i5-12500H, Windows 11 (10.0.26200), Python 3.13.3

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue` O(1), `dequeue` O(1), `size` O(1), `to_list` O(n) | Đảm bảo vào sau ra trước (FIFO) với thao tác thêm cuối và lấy đầu đều O(1), đáp ứng đúng yêu cầu tự cài đặt bằng `Node` ở Phần 1 | `list` của Python vì `pop(0)` tốn O(n) do phải dịch toàn bộ phần tử còn lại về bên trái |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) kết hợp biến đếm `_lien_tiep` | `goi_xe` O(1) | Tách riêng hai mức ưu tiên giúp giữ nguyên thứ tự FIFO trong từng hàng và kiểm soát giới hạn tối đa 3 xe ưu tiên liên tiếp trong O(1) | Một `list` chung rồi sắp xếp/tìm kiếm lại mỗi lần gọi vì tốn O(n) hoặc O(n log n) và khó giữ công bằng theo lượt |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang(value)` duyệt bằng hai con trỏ `prev`, `current` | `roi_hang` O(n) | Tìm và xoá node đầu tiên khớp biển số ngay trên liên kết đơn, cập nhật `head`/`tail` mà không cần tạo lại cả hàng | Dùng mảng/list hoặc sao chép sang hàng mới vì phải cấp phát lại bộ nhớ hoặc dịch phần tử |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich` O(n) (do kiểm tra trùng), `huy_lich` O(n), `hoan_tac` O(1) với `"dat"` / O(n) với `"huy"`, `lam_lai` O(1) với `"dat"` / O(n) với `"huy"` | Ngăn xếp LIFO phù hợp tự nhiên cho thao tác gần nhất được hoàn tác trước và đẩy sang ngăn xếp làm lại; lưu thêm `vi_tri` khi huỷ giúp chèn lại đúng chỗ | Chỉ lưu bản sao toàn bộ `ds_lich` mỗi lần thao tác vì tốn bộ nhớ O(n) cho mỗi bước trong lịch sử |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` (`gan_day`) | `append` O(1), đọc danh sách O(k) với k ≤ 5 | `maxlen=5` tự động loại bỏ phần tử cũ nhất khi vượt quá 5 xe mà không cần kiểm tra độ dài hay `pop(0)` thủ công | `list` thông thường vì cần tự kiểm tra kích thước và `pop(0)` khi đầy |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc giá `BANG_GIA` (tuple `(han_muc, don_gia)`) | `tien_sac` O(b) với b là số bậc giá (b = 3, tức O(1) thực tế) | Xử lý từng bậc giá tuần tự bằng hàm đệ quy gọn gàng, không dùng vòng lặp hay biểu thức tạo list theo đúng ràng buộc đề bài | Vòng lặp `for`/`while` hoặc `sum()` vì vi phạm yêu cầu cài đặt bằng đệ quy |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo một `Node` mới và gắn trực tiếp vào con trỏ `tail` sẵn có. |
| LinkedQueue.dequeue | O(1) | Lấy giá trị ở `head` và dời `head` sang `head.next` không cần duyệt. |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phải duyệt qua toàn bộ n node từ `head` đến `tail` để tìm biển số cần xoá. |
| LichSac.huy_lich | O(n) | Tìm chỉ số bằng `index()` và xoá phần tử ở đầu/giữa `list` bằng `pop(vi_tri)` đều tốn thời gian tuyến tính. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Cần chèn lại biển số vào đúng `vi_tri` cũ trong `ds_lich` bằng `insert()`, làm dịch các phần tử phía sau. |
| TramSac.xe_den | O(n) | Phải kiểm tra biển số có trùng trong `hang_uu_tien` hoặc `hang_thuong` hay chưa bằng cách duyệt qua các phần tử đang chờ. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra điều kiện đếm `_lien_tiep`, `is_empty()`, gọi `dequeue()` ở một trong hai hàng và `append()` vào `deque` có độ dài tối đa 5. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
       n |  list (ms) | LinkedQueue (ms) | deque (ms)
-----------------------------------------------------
    1000 |        0.1 |              0.1 |        0.0
    2000 |        2.8 |              0.2 |        0.0
    4000 |       13.5 |              0.3 |        0.1
    8000 |       58.9 |              0.7 |        0.2
   16000 |      233.2 |              1.5 |        0.4
```

Nhận xét: Khi `n` tăng gấp đôi (từ `2000 → 4000 → 8000 → 16000`), thời gian của `list.pop(0)` tăng xấp xỉ **4 lần** mỗi bước (`2.8 → 13.5 → 58.9 → 233.2 ms`) vì mỗi lần `pop(0)` đều tốn $O(n)$ để dịch phần tử, dẫn đến tổng thời gian là $O(n^2)$. Ngược lại, `LinkedQueue.dequeue()` và `deque.popleft()` chỉ tăng xấp xỉ **2 lần** (`0.2 → 0.3 → 0.7 → 1.5 ms` và `0.1 → 0.2 → 0.4 ms` ở các mức lớn) vì mỗi lần lấy đầu hàng tốn $O(1)$, tổng thời gian cho $n$ lần lấy là $O(n)$. Kết luận: VoltGo nên dùng `LinkedQueue` (hoặc `collections.deque`) thay cho `list.pop(0)` để đảm bảo hiệu năng $O(1)$ cho mỗi lượt gọi xe dù hàng chờ tăng lớn; trong đó `deque` nhanh nhất nhờ được cài đặt bằng C, còn `LinkedQueue` đáp ứng tốt phần tự cài đặt cấu trúc dữ liệu.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt đúng một lượt qua toàn bộ `ds_phien` để cộng dồn `phien["kwh"]`, không làm biến đổi dữ liệu đầu vào. |
| ai_bo_phien_xong | Sai | O(n²) | Vừa duyệt `for phien in ds_phien` vừa gọi `ds_phien.remove(phien)` làm trượt chỉ số nên bỏ sót phiên `"xong"` đứng liền sau phiên `"xong"` trước đó, đồng thời sửa trực tiếp list `ds_phien` (sai yêu cầu không thay đổi input) và tốn $O(n)$ cho mỗi lần `remove`. |
| ai_dem_luot | Đúng kết quả nhưng kém tối ưu | O(n²) | Mỗi vòng lặp tạo list `[cap[0] for cap in ket_qua]` tốn $O(k)$ và gọi `ds_bien_so.count(bs)` tốn $O(n)$, làm tổng độ phức tạp là $O(n^2)$ dù có thể làm trong $O(n)$ bằng `dict`. |
