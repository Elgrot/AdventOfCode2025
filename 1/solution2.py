import numpy as np
from pathlib import Path

if __name__ == '__main__':
    data = Path("./input.txt").read_text().splitlines()

    moves = [50] + [int(d.replace('L', '-').replace('R', '+')) for d in data]
    positions = np.cumsum(moves)

    start, end = positions[:-1], positions[1:]
    # Left to right crossings
    ans = np.sum(np.maximum(0, end // 100 - start // 100))

    # Right to left crossings
    ans += np.sum(np.maximum(0, (start - 1) // 100 - (end - 1) // 100))

    print(int(ans))