# Tính thanh toán - v1

Python3, use built-in modules, copy all 4 lines and run in cmd
    cd submit/bai2
    python3 -m unittest -v
    python3 calc_total_v1.py sample_v1.json
    python3 calc_total_v1.py < sample_v1.json

Kết quả được in ra và ghi vào output_v1.json.
Chạy python3 -m unittest -v > test_results.txt 2>&1 để lưu kết quả unittest.

Sau khi chạy có thể dùng "cd -" để quay lại

- Kết quả thực tế: `output.json`.
- Giả định: phần tử không phải object trả `id: null`; `id` thiếu hoặc không phải chuỗi
  trả INVALID_INPUT; không kiểm tra id trùng (đảm bảo duy nhất).
- JSON sai cú pháp thì chương trình báo lỗi và dừng.