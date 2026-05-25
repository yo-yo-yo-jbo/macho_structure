#!/bin/sh

# Compile
gcc -dynamiclib -o ./tiny.dylib ./tiny.c

# Patch
python3 ./patch.py

# Re-sign ad-hoc
codesign -fs - tiny_cyclic.dylib >/dev/null 2>&1 || true

# Locate the real dyld_info binary
DYLD_INFO=$(xcrun --find dyld_info)

# Trigger
dyld_info ./tiny_cycle.dylib

