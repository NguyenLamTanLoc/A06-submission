Giả định và giới hạn
- Bài 1: header là dòng 1, đúng yêu cầu đề bài.
- Giữ lần xuất hiện đầu tiên của mỗi order_id. Sau đó áp dụng thứ tự lý do: DUPLICATE, STATUS, MISSING_AMOUNT, NEGATIVE_AMOUNT, CURRENCY.
- report.txt không có việc tính lợi nhuận và phân bổ ngân sách vì dữ liệu thiếu.

Kiểm tra
- Bài 1 được chạy lại bằng `python3 submit/bai1/bai1.py`; kết quả có 20 đơn hợp lệ,
  30 dòng bị loại và tổng doanh thu 9.849.600 VND. đối chiếu summary JSON
- Bài 2: Đã có test cases và kết quả đối chiếu.
- Bài 3: Đã có test cases và kết quả đối chiếu, chỉ thêm eligible và sửa điều kiện.

Sử dụng AI
- Hỗ trợ rà soát và debug, phát hiện sai định dạng và điều kiện thiếu ở Bài 1 (Thứ tự ưu tiên chưa chính xác)
- Tạo các test cases của bài 2 và 3, tôi tự kiểm tra lại logic
- Dùng để tìm syntaxes và cách dùng thư viện