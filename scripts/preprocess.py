#!/usr/bin/env python3
"""Simple preprocessor: read a plaintext file of sentences (one per line)
and emit public/data/dictionary.json with a basic schema.

Usage:
  python3 scripts/preprocess.py input.txt > public/data/dictionary.json
"""
import sys
import json
from pathlib import Path

def infer_type(s):
    return 'word' if len(s.split())==1 else 'sentence'

def main():
    if len(sys.argv)<2:
        print('Usage: preprocess.py input.txt',file=sys.stderr);sys.exit(2)
    p = Path(sys.argv[1])
    out = []
    for line in p.read_text(encoding='utf-8').splitlines():
        t = line.strip()
        if not t: continue
        out.append({'text': t, 'type': infer_type(t), 'difficulty': 'medium'})
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__=='__main__':
    main()
