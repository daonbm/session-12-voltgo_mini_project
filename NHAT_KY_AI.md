# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini) | *(Điền link chia sẻ cuộc trò chuyện nếu nộp kèm)* | Phần 2: hoàn thiện `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, sửa `ai_thong_ke.py` (`bo_phien_xong`) và kiểm thử đối chiếu với `test_cong_khai.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "dang_sac"}]` → trả về `30` | Hàm chạy đúng với mọi danh sách hợp lệ (kể cả rỗng trả `0`), độ phức tạp thời gian $O(n)$ và bộ nhớ $O(1)$. |
| ai_bo_phien_xong | Sửa | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` → `ai_bo_phien_xong` trả về sai `[51K-222.22, 51K-333.33]` (sót phiên `"xong"` thứ 2) và làm thay đổi list gốc; bản sửa `bo_phien_xong` trả về đúng `[51K-333.33]` và giữ nguyên 3 phần tử ở list gốc | Vừa duyệt vừa gọi `remove()` khiến phần tử kế tiếp bị nhảy cóc và vi phạm yêu cầu không sửa `ds_phien`, đồng thời có độ phức tạp $O(n^2)$; bản sửa `bo_phien_xong` dùng list comprehension đạt $O(n)$. |
| ai_dem_luot | Sửa (tối ưu hiệu năng khi cần mở rộng) | `["51K-111.11", "30A-222.22", "51K-111.11"]` → trả về đúng `[("51K-111.11", 2), ("30A-222.22", 1)]`, nhưng dùng `count()` trong vòng lặp trên danh sách $n$ biển số khác nhau sẽ thành $O(n^2)$ | Logic trả về đúng thứ tự xuất hiện đầu tiên, nhưng cách cài hiện tại tốn $O(n^2)$ do tạo list tạm và gọi `count()` lặp lại; nên đổi sang đếm bằng `dict` để đạt $O(n)$. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Khi kiểm tra các trường hợp biên cho đầu vào `pin_text` ở `TramSac.xe_den` và `kwh` ở `tien_sac`, nếu chỉ kiểm tra `isinstance(x, int)` hoặc gọi `int(chuoi)` thông thường thì sẽ bỏ lọt hai trường hợp đặc biệt trong Python:
1. `bool` là lớp con của `int` (`isinstance(True, int)` là `True`), nên truyền `True`/`False` sẽ bị coi nhầm là `1`/`0`.
2. `int("1_5")` trong Python không báo lỗi mà trả về `15` dù chuỗi chứa dấu gạch dưới `"_"` không hợp lệ cho người dùng nhập liệu.

Cách phát hiện và sửa: Dùng bộ dữ liệu thử biên `("1_5", True, False, "-1", "101", "15.5", "abc")` để kiểm tra `TramSac.xe_den` và `tien_sac`; sau đó bổ sung kiểm tra tường minh `isinstance(..., bool)` và `"_" in chuoi` để ném đúng `ValueError` theo đặc tả.
