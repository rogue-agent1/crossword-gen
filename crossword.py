import argparse, random

def generate(words, size=20, seed=None):
    if seed: random.seed(seed)
    grid = [["."]*size for _ in range(size)]
    words = [w.upper() for w in sorted(words, key=len, reverse=True)]
    placed = []
    if words:
        w = words[0]
        r, c = size//2, (size-len(w))//2
        for i, ch in enumerate(w): grid[r][c+i] = ch
        placed.append((w, r, c, "across"))
    for word in words[1:]:
        best = None
        for pw, pr, pc, pd in placed:
            for i, ch in enumerate(word):
                for j, pch in enumerate(pw):
                    if ch != pch: continue
                    if pd == "across":
                        nr, nc = pr - i, pc + j
                        if nr < 0 or nr + len(word) > size: continue
                        ok = True
                        for k, wch in enumerate(word):
                            if grid[nr+k][nc] not in (".", wch): ok = False; break
                        if ok: best = (word, nr, nc, "down", i, j)
                    else:
                        nr, nc = pr + j, pc - i
                        if nc < 0 or nc + len(word) > size: continue
                        ok = True
                        for k, wch in enumerate(word):
                            if grid[nr][nc+k] not in (".", wch): ok = False; break
                        if ok: best = (word, nr, nc, "across", i, j)
                if best: break
            if best: break
        if best:
            w, nr, nc, d, _, _ = best
            if d == "across":
                for k, ch in enumerate(w): grid[nr][nc+k] = ch
            else:
                for k, ch in enumerate(w): grid[nr+k][nc] = ch
            placed.append((w, nr, nc, d))
    return grid, placed

def main():
    p = argparse.ArgumentParser(description="Crossword generator")
    p.add_argument("words", nargs="+")
    p.add_argument("-s", "--size", type=int, default=20)
    p.add_argument("--seed", type=int)
    args = p.parse_args()
    grid, placed = generate(args.words, args.size, args.seed)
    for row in grid:
        print(" ".join(c if c != "." else " " for c in row))
    print(f"\nPlaced ({len(placed)}):")
    for w, r, c, d in placed:
        print(f"  {w} at ({r},{c}) {d}")

if __name__ == "__main__":
    main()
