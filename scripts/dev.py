"""Development server script for Brython Template.

Reads environment variables from `.env`, ensures local Brython runtime and
Tailwind CSS v4 assets exist, exports public config to `public/env.json`,
and serves the application via `ThreadingHTTPServer`.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
PUBLIC_DIR = ROOT_DIR / "public"
VENDOR_DIR = PUBLIC_DIR / "vendor"
ASSETS_DIR = PUBLIC_DIR / "assets"
ENV_JSON_PATH = PUBLIC_DIR / "env.json"
TAILWIND_CSS_PATH = ASSETS_DIR / "tailwind.css"
GLOBAL_CSS_PATH = ROOT_DIR / "src" / "styles" / "global.css"


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    """ThreadingHTTPServer with address reuse enabled."""

    allow_reuse_address = True


class AppRequestHandler(SimpleHTTPRequestHandler):
    """Static file handler serving from the repository root."""

    def __init__(self, *args: object, **kwargs: object) -> None:
        super().__init__(*args, directory=str(ROOT_DIR), **kwargs)  # type: ignore[arg-type]

    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".py": "text/plain; charset=utf-8",
        ".svg": "image/svg+xml",
        ".json": "application/json; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".js": "application/javascript; charset=utf-8",
    }


def ensure_brython_vendor() -> None:
    """Install local Brython runtime files into `public/vendor/` if missing."""
    brython_js = VENDOR_DIR / "brython.js"
    brython_stdlib_js = VENDOR_DIR / "brython_stdlib.js"
    if brython_js.exists() and brython_stdlib_js.exists():
        return

    VENDOR_DIR.mkdir(parents=True, exist_ok=True)
    print("[dev] Generating local Brython runtime in public/vendor/ ...")
    subprocess.run(
        [sys.executable, "-m", "brython", "install"],
        cwd=VENDOR_DIR,
        check=True,
    )


def export_public_env() -> dict[str, str]:
    """Export public environment variables to `public/env.json`."""
    public_env = {
        "APP_ENV": os.getenv("APP_ENV", "development"),
        "APP_URL": os.getenv("APP_URL", "http://localhost:5000"),
        "API_BASE_URL": os.getenv("API_BASE_URL", "http://localhost:8000/api"),
    }
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    ENV_JSON_PATH.write_text(json.dumps(public_env, indent=2) + "\n", encoding="utf-8")
    return public_env


def ensure_tailwind_css() -> None:
    """Compile Tailwind CSS v4 if `public/assets/tailwind.css` does not exist."""
    if TAILWIND_CSS_PATH.exists():
        return

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    npx_bin = shutil.which("npx")
    if npx_bin is None:
        print("[dev] Warning: `npx` not found. Skipping initial Tailwind CSS build.")
        return

    print("[dev] Building Tailwind CSS v4 -> public/assets/tailwind.css ...")
    subprocess.run(
        [
            npx_bin,
            "@tailwindcss/cli",
            "-i",
            str(GLOBAL_CSS_PATH),
            "-o",
            str(TAILWIND_CSS_PATH),
        ],
        cwd=ROOT_DIR,
        check=True,
    )


def main() -> None:
    """Load `.env`, prepare assets, and start the HTTP development server."""
    load_dotenv(ROOT_DIR / ".env")
    port = int(os.getenv("PORT", "5000"))

    ensure_brython_vendor()
    public_env = export_public_env()
    ensure_tailwind_css()

    server = ReusableThreadingHTTPServer(("0.0.0.0", port), AppRequestHandler)
    print(f"[dev] Environment: {public_env['APP_ENV']}")
    print(f"[dev] Serving Brython app at http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[dev] Shutting down server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
