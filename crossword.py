#!/usr/bin/env python3
"""Crossword puzzle generator."""
import sys, random
random.seed(42); SIZE=15
WORDS=['PYTHON','ALGORITHM','DATA','HASH','TREE','STACK','CODE','QUEUE','SORT','BINARY','GRAPH','NODE']
grid=[['.']*SIZE for _ in range(SIZE)]; placed=[]
def try_place(word,grid):
    if not placed:
        r,c=SIZE//2,SIZE//2-len(word)//2
        for i,ch in enumerate(word): grid[r][c+i]=ch
        return True
    for r in range(SIZE):
        for c in range(SIZE):
            for dr,dc in [(0,1),(1,0)]:
                for i in range(len(word)):
                    nr,nc=r+i*dr,c+i*dc
                    if 0<=nr<SIZE and 0<=nc<SIZE and grid[nr][nc]==word[i]:
                        ok=True
                        for j in range(len(word)):
                            pr,pc=r+j*dr,c+j*dc
                            if not(0<=pr<SIZE and 0<=pc<SIZE): ok=False; break
                            if grid[pr][pc]!='.' and grid[pr][pc]!=word[j]: ok=False; break
                        if ok:
                            for j in range(len(word)): grid[r+j*dr][c+j*dc]=word[j]
                            return True
    return False
random.shuffle(WORDS)
for word in WORDS:
    backup=[r[:] for r in grid]
    if try_place(word,grid): placed.append(word)
    else: grid=backup
for row in grid: print(' '.join(c if c!='.' else ' ' for c in row))
print(f"\nWords: {', '.join(sorted(placed))}")
