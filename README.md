# Brython Production Template

Template Frontend Python hiện đại sử dụng **Brython** kết hợp **Tailwind CSS v4**, tối ưu cho cả làm việc **Solo** lẫn **Team** với quy trình kiểm tra kiểu tĩnh nghiêm ngặt (`mypy --strict`), linter tốc độ cao (`ruff`), và Git Hooks tự động.

## Tech Stack

| Thành phần                  | Công nghệ / Gói                             | Phiên bản (`pyproject.toml` / `package.json`) |
| --------------------------- | ------------------------------------------- | --------------------------------------------- |
| Python Runtime (Browser)    | `brython`                                   | `>=3.15.0`                                    |
| Python Version              | Python                                      | `3.12+` (`.python-version`)                   |
| Type Checker                | `mypy` (`strict = true`)                    | `>=2.4.1`                                     |
| Linter & Formatter (Python) | `ruff`                                      | `>=0.17.6`                                    |
| Test Runner                 | `pytest`                                    | `>=9.2.0`                                     |
| Env Loader (Dev Server)     | `python-dotenv`                             | `>=1.2.4`                                     |
| CSS Framework               | `tailwindcss` & `@tailwindcss/cli`          | `^4.3.5`                                      |
| Formatter (Web/Docs)        | `prettier` + `prettier-plugin-tailwindcss`  | `^3.10.1` / `^0.8.1`                          |
| Git Hooks & Commit Lint     | `husky` + `lint-staged` + `@commitlint/cli` | `^9.1.7` / `^16.4.0` / `^20.5.3`              |

## Yêu cầu hệ thống

- **Python 3.12+** (theo `.python-version`)
- **uv** (trình quản lý gói & môi trường ảo Python)
- **Node.js 22 LTS** (theo `.nvmrc`) và **npm**
- **VS Code Extensions khuyến nghị** (đã khai báo trong `.vscode/extensions.json`):
  - **Ruff** (`charliermarsh.ruff`)
  - **Pylance** (`ms-python.vscode-pylance`)
  - **Tailwind CSS IntelliSense** (`bradlc.vscode-tailwindcss`)
  - **Prettier** (`esbenp.prettier-vscode`)

## Quick Start

```bash
git clone <repo-url>
cd brython_template
cp .env.example .env
uv sync
npm install
npm run dev
```

Sau khi chạy `npm run dev`, truy cập ứng dụng tại: `http://localhost:5000`

## Biến môi trường (`.env`)

| Biến           | Mặc định                    | Mô tả                                                                                             |
| -------------- | --------------------------- | ------------------------------------------------------------------------------------------------- |
| `PORT`         | `5000`                      | Cổng chạy server phát triển trong `scripts/dev.py`. Đổi cổng bằng cách sửa trực tiếp giá trị này. |
| `APP_ENV`      | `development`               | Tên môi trường hiện tại (`development`, `staging`, `production`), được xuất ra `public/env.json`. |
| `APP_URL`      | `http://localhost:5000`     | URL gốc của ứng dụng frontend.                                                                    |
| `API_BASE_URL` | `http://localhost:8000/api` | URL gốc của Backend API dùng bởi `src/lib/http_client.py`.                                        |

## Cấu trúc thư mục & Nguyên tắc phân chia code

```text
public/
├── assets/               # Chứa tailwind.css được biên dịch & tài nguyên tĩnh
├── vendor/               # Chứa brython.js & brython_stdlib.js sinh từ brython-cli
└── favicon.svg
scripts/
└── dev.py                # Đọc .env, đồng bộ vendor/env.json & chạy HTTP server
src/
├── app_types/            # Global API models (tránh đặt tên `types` để không đè stdlib `types`)
├── components/ui/        # UI components tái sử dụng toàn app (AppButton, AppInput...)
├── config/env.py         # Validate & export cấu hình từ ./public/env.json
├── features/<name>/      # Chia theo nghiệp vụ (api, components, schemas, services, types)
├── layouts/              # Khung giao diện chính (Navbar, Outlet, Footer)
├── lib/                  # Core utilities (http_client.py, validator.py)
├── pages/                # CHỈ chứa controller trang mỏng, mount component của feature
├── router/               # Định tuyến client-side (hash router)
├── stores/               # Global reactive store chia sẻ state toàn app
├── styles/global.css     # Entry Tailwind CSS v4 (@import "tailwindcss";)
├── utils/cn.py           # Helper gộp & loại bỏ trùng lặp class Tailwind
└── main.py               # Entry point Brython khởi tạo env, store & router
```

- **`src/pages/`**: Giữ thật mỏng, chỉ ánh xạ route và gọi component gốc từ `src/features/`.
- **`src/features/`**: Chứa toàn bộ logic nghiệp vụ theo từng domain; mỗi thành viên có thể phụ trách độc lập một thư mục feature.
- **`src/components/ui/`**: Chỉ đặt các UI primitive dùng chung xuyên suốt nhiều feature.
- **`src/stores/`**: Lưu trữ state toàn cục (route hiện tại, cấu hình môi trường, session...).
- **`src/app_types/`**: Đặt tên `app_types` thay vì `types` để tránh xung đột với module `types` chuẩn của Python.

## NPM Scripts

| Lệnh                 | Công dụng                                                                                                            |
| -------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `npm run dev`        | Đồng bộ Brython vendor, xuất `public/env.json`, build Tailwind nếu thiếu và chạy dev server tại `PORT` trong `.env`. |
| `npm run build`      | Sinh lại runtime Brython local và biên dịch Tailwind CSS v4 chế độ `--minify`.                                       |
| `npm run preview`    | Chạy server kiểm tra bản build hiện tại.                                                                             |
| `npm run type-check` | Kiểm tra kiểu tĩnh toàn bộ `src/` với `mypy --strict`.                                                               |
| `npm run lint`       | Kiểm tra chất lượng mã nguồn Python với `ruff`.                                                                      |
| `npm run format`     | Format Python (`ruff format`) và HTML/CSS/JSON/Markdown (`prettier`).                                                |

## Quy ước Git Commit (Conventional Commits)

Mọi commit được kiểm tra tự động qua **Husky** + **Commitlint**:

- `feat: ...` — Thêm tính năng mới
- `fix: ...` — Sửa lỗi
- `refactor: ...` — Tái cấu trúc mã nguồn không đổi hành vi
- `docs: ...` — Cập nhật tài liệu
- `chore: ...` — Cập nhật cấu hình, tooling, dependencies
