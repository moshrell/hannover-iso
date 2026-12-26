"""Dreiecke eines Pakets lesen (volle Fassung); versteht auch die verdichteten Pakete aus tools/leicht.mjs."""
import numpy as np
def lies(d, o, k):
    m, l = k['i'], k.get('lod')
    if not l: return np.frombuffer(d, np.uint32, m, o).reshape(-1, 3)
    b = np.frombuffer(d, np.uint8, m * 4, o).reshape(4, m).astype(np.int64); u = b[0] | b[1] << 8 | b[2] << 16 | b[3] << 24
    return np.cumsum((u >> 1) ^ -(u & 1))[:l['n']].astype(np.uint32).reshape(-1, 3)
