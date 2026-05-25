#!/usr/bin/env python3
import sys
import shutil

# Fine-tunables
SRC = 'tiny.dylib'
DST = 'tiny_cycle.dylib'
DATAOFF, DATASIZE = 16432, 24

def main():
    """
        Patches the LC_DYLD_EXPORTS_TRIE blob of tiny.dylib with a cyclic Trie.
        Layout (8 bytes total, well under the original 24-byte trie blob):
            offset 0: node A  -> { terminalSize=0, childCount=1, edge='\0', childOffset=4 }
            offset 4: node B  -> { terminalSize=0, childCount=1, edge='\0', childOffset=4 }
        Node B's only child is itself (offset 4), creating a self-loop with no ULEB128 sentinel and no string growth.
    """

    # Copy to destination
    shutil.copy(SRC, DST)

    # Define the Trie
    trie = bytes([
        0x00, 0x01, 0x00, 0x04,   # node A @ offset 0  -> child @ offset 4
        0x00, 0x01, 0x00, 0x04,   # node B @ offset 4  -> child @ offset 4 (self)
    ])
    assert len(trie) <= DATASIZE, Exception('Invalid Trie')
    payload = trie + b'\x00' * (DATASIZE - len(trie))
    with open(DST, 'r+b') as fp:
        fp.seek(DATAOFF)
        fp.write(payload)

if __name__ == '__main__':
    main()

