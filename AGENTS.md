# Brython Template — Architecture & AI Agent Rules

## Runtime & Entry Point

- Nạp runtime Brython local từ `./public/vendor/brython.js` và `./public/vendor/brython_stdlib.js` (sinh qua `brython-cli install`).
- Khởi chạy trong `index.html` với `brython({'pythonpath': ['src']})` và `<script type="text/python" src="./src/main.py"></script>`.
- **Cấm tuyệt đối:** viết code Python inline dài trong `index.html`, dùng `requests` đồng bộ gây treo trình duyệt, hoặc cài gói có C-extension (`numpy`, `pydantic-core`, v.v.).

## DOM, Async & Validation

- Thao tác DOM qua `browser` (`document`, `window`, `html`, `.bind()`).
- Gọi API bất đồng bộ qua `browser.ajax` (hoặc `browser.aio`) thông qua `src/lib/http_client.py`.
- Xử lý tác vụ nền nặng qua `browser.worker`.
- Validate dữ liệu bằng Pure-Python `BaseSchema` & `ValidationError` tại `src/lib/validator.py`.

## Tổ chức mã nguồn (Thin Pages + Feature-Based Hybrid)

- Giữ `index.html` và `src/pages/` thật mỏng: chỉ ánh xạ route và mount component gốc của feature.
- Toàn bộ nghiệp vụ đặt trong `src/features/<feature_name>/` (`api/`, `components/`, `schemas/`, `services/`, `types/`).
- Đặt global API models trong `src/app_types/` (KHÔNG đặt tên `types/` để tránh đè stdlib `types`).
- Global UI components đặt trong `src/components/ui/`; state dùng chung đặt trong `src/stores/`.
- Đọc cấu hình runtime từ `./public/env.json` qua `src/config/env.py`.

## Styling, Quality & Git

- Dùng Tailwind CSS v4 qua `@tailwindcss/cli` (`src/styles/global.css` -> `public/assets/tailwind.css`).
- Tuân thủ `mypy --strict` (`npm run type-check`) và `ruff` (`npm run lint`).
- Commit theo chuẩn Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`).
