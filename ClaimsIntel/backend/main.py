import sys

import uvicorn

from config import ConfigError, get_settings

try:
    from app import init_app

    app = init_app()
except ConfigError as exc:
    sys.exit(f"Configuration error:\n{exc}")

if __name__ == "__main__":
    settings = get_settings()
    uvicorn.run("main:app", host=settings.HOST, port=settings.PORT, reload=True)
