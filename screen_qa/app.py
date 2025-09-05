from __future__ import annotations

from .ui.main_window import run_gui_app


def main() -> int:
    return run_gui_app()


if __name__ == "__main__":
    raise SystemExit(main()) 