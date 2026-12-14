# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini) | Phiên làm việc cục bộ trên Antigravity IDE | Phần 2: `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `ai_thong_ke.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"kwh": 10}, {"kwh": 25}]` → `35`; `[]` → `0` | Hàm ngắn gọn, đúng yêu cầu và đạt độ phức tạp tối ưu O(n). |
| ai_bo_phien_xong | Sửa | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}]` → trả về `[{"bien_so": "51K-222.22", ...}]` (bị sót) và sửa luôn list gốc | Sai kép: vừa làm biến đổi `ds_phien` đầu vào, vừa bỏ sót phần tử khi hai phiên `"xong"` đứng cạnh nhau; bản sửa `bo_phien_xong` dùng list comprehension trả list mới trong O(n). |
| ai_dem_luot | Sửa (hoặc loại bỏ nếu n lớn) | Danh sách 10.000 biển số lặp lại hoặc `["51K-111.11", "30A-222.22", "51K-111.11"]` → kết quả đúng `[("51K-111.11", 2), ("30A-222.22", 1)]` nhưng chạy O(n²) | Kết quả đúng thứ tự xuất hiện đầu tiên nhưng thuật toán O(n²) do tạo list kiểm tra trùng và gọi `.count()` trong vòng lặp; nếu dùng cho dữ liệu lớn cần viết lại. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Khi kiểm tra các trường hợp biên cho Phần 2 (`tram_sac.py`, `tien_sac.py`, `main.py`), các test tự kiểm chứng đã tập trung vào những tình huống dễ sai:
- **Kiểm tra kiểu dữ liệu `pin_text` trong `TramSac.xe_den`**: Nếu chỉ dùng `int(pin_text)`, giá trị `bool` (`True`/`False`) hoặc số thực (`"15.5"`) hoặc chuỗi rỗng `""` có thể gây lỗi hoặc nhận nhầm thành `0`/`1`. Đã bổ sung kiểm tra tường minh `isinstance(pin_text, bool)` và bắt `ValueError` khi ép kiểu chuỗi để luôn báo đúng `"Pin phải là số nguyên từ 0 đến 100"`.
- **Chức năng 6 trong `main.py` (`huy_lich`)**: Theo đặc tả SRS mục 3.2, khi biển số hợp lệ nhưng không có trong lịch (`"Lỗi: Không có lịch của xe này"`), chương trình vẫn phải in thêm dòng `Lịch sạc: <ds>`; chỉ khi báo `"Lỗi: Biển số không hợp lệ"` hoặc `"Lỗi: Xe đã có lịch sạc"` mới không in dòng `Lịch sạc:`.
- **Tính tiền bậc thang (`tien_sac`)**: Kiểm tra các mốc biên `kwh = 0` (`0đ`), `kwh = 10` (`35.000đ`), `kwh = 30` (`115.000đ`), `kwh = 35` (`137.500đ`) và bảng giá tuỳ chỉnh `[(5, 1000), (10, 2000), (None, 3000)]` với `kwh = 25` (`55.000đ`).
