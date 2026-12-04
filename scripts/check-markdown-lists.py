#!/usr/bin/env python3
"""Flag nested list items indented 1-3 spaces under a parent list item.

Python-Markdown (used by MkDocs) needs 4 spaces to nest a list. With fewer,
the nested items render as extra items in the parent list, so a 4-step
procedure can show up as 15 numbered steps.

Usage: python3 scripts/check-markdown-lists.py docs
"""
import re,sys,glob
bad=0
for f in sorted(glob.glob(sys.argv[1]+'/**/*.md',recursive=True)):
    lines=open(f,encoding='utf-8').read().split('\n'); infence=False; inlist=False
    for i,l in enumerate(lines,1):
        if l.lstrip().startswith(('```','~~~')): infence=not infence; continue
        if infence: continue
        if re.match(r'^([-*+]|\d+[.)])\s',l): inlist=True; continue
        if re.match(r'^\S',l) and not re.match(r'^([-*+]|\d+[.)])\s',l): inlist=False
        if inlist and re.match(r'^ {1,3}([-*+]|\d+[.)])\s',l):
            bad+=1; print(f"{f}:{i}: nested list item indented {len(l)-len(l.lstrip())} spaces (needs 4): {l.strip()[:60]}")
print(f"{bad} problem(s)"); sys.exit(1 if bad else 0)
