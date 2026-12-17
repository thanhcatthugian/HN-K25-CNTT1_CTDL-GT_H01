# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:Quách Trần Anh**
- **Lớp:CNTT1**
- **Link repository:**
- **Hệ điều hành (Windows/macOS): Windows 10**
- **Phiên bản Python (gõ `python --version`): Python 3.14.5**

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_don_giat | O(n)| Có sử dụng 1 vòng for để duyệt qua phần tử|
| loc_trung | O(n^2)| Sử dụng 1 vòng lặp for để duyệt phần tử và thực hiện liên tiếp hành động append vào 1 list mới|
| goi_het | O( n log n)| Sử dụng vòn while duyệt qua vòn lặp và thực hiện liên tiếp hành động append vào một list mới |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
false_count = 0
    true_count = 0
    for i in range(len(ma)):
        if ma[i]==ma[-(i+1)]:
            true_count+=1
        else:
            false_count+=1
    if false_count>0:
        return False
    elif false_count == 0 and true_count>1:
        return True
    return la_doi_xung(ma[1:-1])

```

### b) Tên lỗi Python báo

```text
Trường hợp vẫn để như cũ thì sẽ luôn chạy đúng 

```

### b) Nguyên nhân
do đnag tính len trên 1 là luôn trả True

