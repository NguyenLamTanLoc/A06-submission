# Tính thanh toán v2

Python3, use built-in modules, copy all 4 lines and run in cmd
    cd submit/bai3
    python3 -m unittest -v
    python3 calc_total_v2.py sample_v2.json
    python3 calc_total_v2.py < sample_v2.json
    

Kết quả được in ra và ghi vào output_v2.json.
Chạy python3 -m unittest -v > test_results.txt 2>&1 để lưu kết quả unittest.

Sau khi chạy có thể dùng "cd -" để quay lại

## Thay đổi so với v1
- Thêm trường bắt buộc `eligible`: số nguyên từ 0 đến subtotal.
- Điều kiện giảm, mức 9% và trần 95.000 áp dụng trên `eligible`.
- Miễn phí giao hàng và tổng vẫn dựa trên `subtotal`.

