# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Nguyễn Minh Khôi
- **Lớp:** CNTT6
- **Link repository:** https://github.com/MinhKhoi1706/IT301A-KS25-ss12-miniproject.git
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 183 Stepping 1 (GenuineIntel), Windows 11, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`) | `enqueue` O(1), `dequeue` O(1), `size` O(1) | Đảm bảo vào trước ra trước (FIFO) với thao tác đầu và cuối đều O(1), không phải dịch chuyển phần tử | `list` của Python vì `pop(0)` tốn O(n) do phải dịch toàn bộ phần tử còn lại |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe` O(1) | Tách riêng hai mức ưu tiên giúp lấy xe mỗi nhóm O(1), kết hợp biến đếm tránh xe thường bị chờ vô hạn | Một hàng duy nhất dùng `list.sort()` vì chèn/sắp xếp tốn O(n) hoặc O(n log n) |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` duyệt tuyến tính trên `Node` | `roi_hang` O(n) | Tìm node đầu tiên khớp biển số và nối lại con trỏ `next` tại chỗ không cần cấp phát lại mảng | `set`/`dict` bị cấm theo ràng buộc C-03; `list.remove` tuy cũng O(n) nhưng không giữ được O(1) cho `dequeue` |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich` O(n) (kiểm tra trùng), `huy_lich` O(n), `hoan_tac`/`lam_lai` O(1) cho stack | `list` giữ thứ tự lượt sạc và cho phép `insert(vi_tri, bs)` khi hoàn tác huỷ; hai stack lưu thao tác theo LIFO rất tự nhiên | Dùng một stack duy nhất vì không hỗ trợ Làm lại sau khi Hoàn tác |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` O(1) | Tự động loại bỏ phần tử cũ nhất ở đầu khi vượt quá 5 xe với chi phí O(1) | `list` vì phải tự kiểm tra độ dài và gọi `pop(0)` tốn O(n) |
| Tính tiền theo bậc (FR-08) | Đệ quy trên `list` bảng giá `BANG_GIA` | `tien_sac` O(k) với k là số bậc giá | Phù hợp với định nghĩa bảng giá bậc thang gồm danh sách các bậc và thoả mãn yêu cầu không dùng vòng lặp | Vòng lặp `for`/`while` bị cấm theo ràng buộc FR-08 |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo một `Node` mới và cập nhật con trỏ `tail` (và `head` nếu hàng rỗng). |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị ở `head` và dời `head` sang `head.next` mà không duyệt hàng. |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phải duyệt hết n node từ `head` đến `tail` để tìm biển số. |
| LichSac.huy_lich | O(n) | Tìm vị trí và xoá phần tử khỏi `list` `ds_lich` đều tốn thời gian tuyến tính O(n). |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | `ds_lich.insert(vi_tri, bien_so)` phải dịch các phần tử phía sau sang phải một vị trí. |
| TramSac.xe_den | O(n) | Phải duyệt các phần tử trong hai hàng chờ để kiểm tra xe đã có trong hàng hay chưa. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, biến đếm `_lien_tiep`, gọi `dequeue()` O(1) và `gan_day.append()` O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 325.2 | 2.2 | 0.5
40000 | 1356.5 | 4.2 | 0.8
80000 | 5403.1 | 7.9 | 1.8
```

Nhận xét: Khi `n` gấp đôi (20.000 → 40.000 → 80.000), thời gian của `list.pop(0)` tăng khoảng 4 lần mỗi bước (325,2 ms → 1.356,5 ms → 5.403,1 ms) do mỗi lần `pop(0)` tốn O(n) nên tổng chi phí cho `n` lần là O(n²). Ngược lại, `LinkedQueue` (2,2 ms → 4,2 ms → 7,9 ms) và `deque` (0,5 ms → 0,8 ms → 1,8 ms) chỉ tăng khoảng 2 lần khi `n` gấp đôi vì thao tác lấy đầu đều là O(1), tổng thời gian là O(n). Với VoltGo, cần dùng cấu trúc hàng đợi O(1) (`LinkedQueue` tự cài theo yêu cầu thư viện hoặc `collections.deque` trong thực tế vì `deque` cài bằng C nên nhanh hơn hằng số).

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua từng phiên một lần để cộng dồn `phien["kwh"]`, trả về đúng tổng kWh. |
| ai_bo_phien_xong | Sai | O(n²) | Gọi `ds_phien.remove(phien)` vừa làm thay đổi list đầu vào, vừa làm dịch chỉ số khiến vòng `for` bỏ sót phần tử `"xong"` đứng liền sau một phần tử `"xong"` khác; đồng thời `remove` tốn O(n) trong vòng lặp O(n). |
| ai_dem_luot | Đúng (nhưng chậm) | O(n²) | Mỗi lần lặp lại tạo list `[cap[0] for cap in ket_qua]` để kiểm tra trùng và gọi `ds_bien_so.count(bs)` tốn O(n) bên trong vòng lặp O(n). |
