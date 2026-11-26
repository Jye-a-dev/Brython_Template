## Mô tả thay đổi

<!-- Tóm tắt ngắn gọn thay đổi và lý do -->

## Loại thay đổi

- [ ] `feat`: Tính năng mới
- [ ] `fix`: Sửa lỗi
- [ ] `refactor`: Tái cấu trúc mã nguồn
- [ ] `docs`: Cập nhật tài liệu
- [ ] `chore`: Cấu hình / tooling

## Checklist kiểm tra

- [ ] `npm run type-check` (mypy strict) pass 100%
- [ ] `npm run lint` (ruff) không có cảnh báo
- [ ] `npm run build` thành công
- [ ] Không chứa code Python inline trong `index.html`, không dùng `requests` đồng bộ hay gói C-extension
