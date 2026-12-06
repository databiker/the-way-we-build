"""Compatibility entry point for the existing CI workflow; validation lives in book.py."""
from book import main

if __name__ == "__main__":
    raise SystemExit(main())
