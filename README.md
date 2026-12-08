# JournalHub — Trang web Tổng hợp & Tự động Cập nhật Tạp chí Khoa học

Hệ thống web tĩnh triển khai miễn phí trên **GitHub Pages**, kết hợp **GitHub Actions** để tự động cập nhật chỉ số tạp chí định kỳ hàng tháng từ OpenAlex API (CC0).

## Cấu trúc thư mục
- `index.html`: Giao diện web tra cứu, lọc đa tiêu chí, so sánh song song, biểu đồ thống kê và tra cứu OpenAlex trực tiếp.
- `data/journals.json`: Cơ sở dữ liệu tạp chí (ISSN, hạng Q, JIF, SJR, CiteScore, mô hình Hybrid/Open/Subscription, APC, liên kết).
- `scripts/update_journals.py`: Script Python tự động đồng bộ chỉ số mới từ OpenAlex API (chỉ dùng thư viện chuẩn Python).
- `.github/workflows/update-journals.yml`: Lịch chạy GitHub Actions định kỳ ngày 01 hàng tháng.

## Hướng dẫn triển khai lên GitHub (5 phút)
1. Tạo repository mới trên GitHub (ví dụ `journal-hub`, chế độ Public) và đẩy toàn bộ mã nguồn lên nhánh `main`.
2. Vào **Settings → Pages** → chọn **Deploy from a branch**, nhánh `main`, thư mục `/ (root)` → **Save**.
3. Vào **Settings → Actions → General → Workflow permissions** → chọn **Read and write permissions** → **Save**.
4. Vào tab **Actions → Auto Update Journal Metrics → Run workflow** để chạy thử lần đầu.
