#!/usr/bin/env python3
"""path_tool - Inspect, deduplicate, and manage PATH entries."""
import sys, os, pathlib

def show():
    paths = os.environ.get('PATH','').split(':')
    for i, p in enumerate(paths):
        exists = '✅' if pathlib.Path(p).is_dir() else '❌'
        dupe = '🔄' if p in paths[:i] else '  '
        print(f"{i+1:3} {exists} {dupe} {p}")

def dedup():
    seen, result = set(), []
    for p in os.environ.get('PATH','').split(':'):
        if p not in seen:
            seen.add(p); result.append(p)
    print(':'.join(result))

def find_cmd(name):
    for p in os.environ.get('PATH','').split(':'):
        full = pathlib.Path(p) / name
        if full.exists() and os.access(full, os.X_OK):
            print(f"  {full} ({os.stat(full).st_size} bytes)")

def broken():
    for p in os.environ.get('PATH','').split(':'):
        if not pathlib.Path(p).is_dir():
            print(f"  ❌ {p}")

def main():
    args = sys.argv[1:]
    if not args or args[0] == 'show': show()
    elif args[0] == 'dedup': dedup()
    elif args[0] == 'find' and len(args) > 1: find_cmd(args[1])
    elif args[0] == 'broken': broken()
    else: print("Usage: path_tool.py [show|dedup|find CMD|broken]")

if __name__ == '__main__': main()
