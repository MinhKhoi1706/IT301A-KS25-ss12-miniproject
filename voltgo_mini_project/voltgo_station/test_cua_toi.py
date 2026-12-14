"""Phần 1 (AI-0): bộ test tự viết cho ctdl.py và lich_sac.py (FR-01 – FR-03)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_mot_phan_tu():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("A") is False

    # dequeue và peek trên hàng rỗng phải báo IndexError("hàng đợi rỗng")
    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng rỗng"
    except IndexError as e:
        assert "hàng đợi rỗng" in str(e)

    try:
        q.peek()
        assert False, "Phải báo IndexError khi peek hàng rỗng"
    except IndexError as e:
        assert "hàng đợi rỗng" in str(e)

    # Thêm 1 phần tử rồi lấy hết, sau đó thêm lại
    q.enqueue("A")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    q.enqueue("B")
    assert q.size() == 1
    assert q.to_list() == ["B"]
    assert q.dequeue() == "B"


def test_queue_roi_hang_cac_vi_tri():
    # Rời hàng khi chỉ có 1 phần tử
    q1 = LinkedQueue()
    q1.enqueue("X")
    assert q1.roi_hang("X") is True
    assert q1.is_empty() is True
    assert q1.size() == 0
    assert q1.head is None and q1.tail is None
    q1.enqueue("Y")
    assert q1.to_list() == ["Y"]

    # Rời hàng ở đầu và ở cuối, kiểm tra tail vẫn đúng khi enqueue thêm
    q2 = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q2.enqueue(x)
    assert q2.roi_hang("A") is True
    assert q2.to_list() == ["B", "C", "D"]
    assert q2.size() == 3
    assert q2.roi_hang("D") is True
    assert q2.to_list() == ["B", "C"]
    assert q2.size() == 2
    q2.enqueue("E")
    assert q2.to_list() == ["B", "C", "E"]
    assert q2.roi_hang("KHONG_CO") is False

    # Chỉ bỏ node đầu tiên khớp giá trị
    q3 = LinkedQueue()
    for x in ["A", "B", "A"]:
        q3.enqueue(x)
    assert q3.roi_hang("A") is True
    assert q3.to_list() == ["B", "A"]


def test_stack_rong_mot_phan_tu_va_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    try:
        s.pop()
        assert False, "Phải báo IndexError khi pop ngăn xếp rỗng"
    except IndexError as e:
        assert "ngăn xếp rỗng" in str(e)

    try:
        s.peek()
        assert False, "Phải báo IndexError khi peek ngăn xếp rỗng"
    except IndexError as e:
        assert "ngăn xếp rỗng" in str(e)

    s.push(10)
    assert s.size() == 1
    assert s.peek() == 10
    assert s.pop() == 10
    assert s.is_empty() is True
    assert s.size() == 0

    s.push(1)
    s.push(2)
    s.push(3)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    try:
        s.pop()
        assert False, "Phải báo IndexError sau khi clear"
    except IndexError as e:
        assert "ngăn xếp rỗng" in str(e)

    s.push(99)
    assert s.peek() == 99
    assert s.size() == 1


def test_lich_sac_rong_va_trung():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi đặt trùng biển số"
    except ValueError as e:
        assert "Xe đã có lịch sạc" in str(e)

    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_sac_huy_nhieu_vi_tri_va_hoan_tac():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    # Huỷ phần tử ở cuối và ở giữa rồi hoàn tác theo thứ tự ngược lại
    assert lich.huy_lich("51K-333.33") is True
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11"]

    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    assert lich.lam_lai() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại không được xoá ngăn xếp làm lại
    assert lich.huy_lich("51K-999.99") is False
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError"
    except ValueError:
        pass

    # Thao tác mới thành công phải xoá ngăn xếp làm lại
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
