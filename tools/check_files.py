#!/usr/bin/env python3
"""
يفحص ملفات الحروف قبل النشر: الأسماء، العدد، حجم الصفحة A4، عدد الصفحات، والحجم.
الاستخدام: python3 tools/check_files.py
"""
import os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from letters import LETTERS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problems, ok = [], 0
for l in LETTERS:
    f = os.path.join(ROOT, "files", l["file"] + ".pdf")
    if not os.path.isfile(f):
        problems.append(f"{l['ch']} ناقص: files/{l['file']}.pdf"); continue
    info = subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout
    pages = next((int(x.split()[-1]) for x in info.splitlines() if x.startswith("Pages:")), 0)
    size = next((x for x in info.splitlines() if x.startswith("Page size:")), "")
    kb = os.path.getsize(f) // 1024
    notes = []
    if pages < 1: notes.append("ملف تالف")
    if "A4" not in size and not ("595" in size and "84" in size): notes.append("ليس A4")
    if kb > 2048: notes.append(f"حجمه {kb}KB (أكبر من 2MB)")
    if notes: problems.append(f"{l['ch']} {l['file']}.pdf: " + "، ".join(notes))
    else: ok += 1
print(f"سليم: {ok}/28")
for p in problems: print(" -", p)
sys.exit(1 if problems else 0)
