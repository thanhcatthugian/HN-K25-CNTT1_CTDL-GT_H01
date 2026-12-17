"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_kg(ds_kg):
    """Tổng số kg đồ trong list ds_kg, tính bằng đệ quy.
    Ví dụ: tong_kg([5, 3, 8]) trả 16; tong_kg([]) trả 0."""
    if ds_kg == []:
        return 0
    return ds_kg[0]+tong_kg(ds_kg[1:])



def la_doi_xung(ma):
    """Mã giảm giá đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("CPC") trả True; la_doi_xung("CP") trả False."""
    # SUA_LOI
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

