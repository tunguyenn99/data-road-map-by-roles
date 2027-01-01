# /// script
# requires-python = ">=3.10"
# dependencies = ["openpyxl>=3.1"]
# ///
"""Tạo bản công bố của file tin tuyển dụng: che email và số điện thoại.

Chạy: uv run research/mask_contacts.py
"""
import re
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent
RAW = HERE / "xomjob-job-listings-2026.xlsx"
PUBLIC = HERE / "xomjob-job-listings-2026-public.xlsx"

AT = r"\s?(?:@|&#64;|&#x40;|&commat;|\[at\]|\(at\))\s?"
TAG = r"(?:</?\w[^<>]{0,300}>){0,6}"  # email đôi khi bị thẻ HTML cắt đôi
EMAIL = re.compile(r"(?<![\w.+\-])[\w.+\-]{1,64}" + TAG + AT + TAG + r"[\w\-]+(?:" + TAG + r"[\w\-]+)?(?:" + TAG + r"\." + TAG + r"[\w\-]+)+", re.I)
TELEGRAM = re.compile(r"(telegram[^<>@]{0,15})@\w+", re.I)
GAP = r"(?:[\s.\-()]|&nbsp;){0,2}"
PHONES = [
    re.compile(r"(?<![\d.,=%\-])(?:\(?\+?84\)?" + GAP + r"(?:\(0\)" + GAP + r")?|\(?0)(?:[2-9])(?:" + GAP + r"\d){8,9}(?!\d)"),
    re.compile(r"(?<![\w.,/])\+\d{1,3}(?:" + GAP + r"\d){8,11}(?!\d)"),
]


def mask(s):
    if re.search(AT, s, re.I):
        s = EMAIL.sub("[email đã che]", s)
    s = TELEGRAM.sub(r"\1[tài khoản đã che]", s)
    for p in PHONES:
        s = p.sub("[SĐT đã che]", s)
    return s


def main():
    wb = load_workbook(RAW)
    changed = 0
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and not c.value.startswith("http"):
                    new = mask(c.value)
                    if new != c.value:
                        c.value = new
                        changed += 1
    wb["Thông tin xuất"]["B2"] = "Dữ liệu tác giả thu thập"  # không lộ tên hệ thống nội bộ
    wb.save(PUBLIC)
    print(f"Đã che {changed} ô -> {PUBLIC.name}")


if __name__ == "__main__":
    main()
