"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG01")
    q.enqueue("DG02")
    q.enqueue("DG03")

    ket_qua = q.roi_hang("DG03")

    assert ket_qua is True
    assert q.to_list() == ["DG01", "DG02"]
    assert q.size() == 2
    assert q.tail.value == "DG02"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG01")
    q.enqueue("DG02")
    q.enqueue("DG03")

    ket_qua = q.roi_hang("DG01")

    assert ket_qua is True
    assert q.to_list() == ["DG02", "DG03"]
    assert q.size() == 2
    assert q.head.value == "DG02"