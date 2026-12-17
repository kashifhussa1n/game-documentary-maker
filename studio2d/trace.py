"""Turn a flat-coloured reference drawing into smooth vector layers (numpy only).

trace_part(rgba, mask, k) -> list of layers [{'color': '#rrggbb', 'loops': [[(x, y), ...], ...]}], lightest first, so darker
layers (shading, then the ink lines) are drawn on top. Each layer is filled even-odd (holes work). Edges are simplified and
smoothed (Chaikin), so the jagged pixel steps and sharp triangles become eased curves.
"""
import numpy as np


def kmeans(X, k, iters=20, seed=0):
    r = np.random.RandomState(seed)
    C = X[r.choice(len(X), k, replace=False)].astype(float)
    for _ in range(iters):
        d = ((X[:, None, :] - C[None]) ** 2).sum(2); lab = d.argmin(1)
        for j in range(k):
            if (lab == j).any(): C[j] = X[lab == j].mean(0)
    return C, lab


def mode_filter(L, k, valid, n=1):
    """majority vote in a 3x3 window, `n` passes (cleans anti-alias speckle)"""
    for _ in range(n):
        H, W = L.shape; cnt = np.zeros((k, H, W), np.int16)
        P = np.pad(L, 1, constant_values=-1)
        for dy in (0, 1, 2):
            for dx in (0, 1, 2):
                S = P[dy:dy + H, dx:dx + W]
                for j in range(k): cnt[j] += (S == j)
        L = np.where(valid, cnt.argmax(0), -1)
    return L


def dilate(m, r=1):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


def marching(m):
    """closed contour loops of a binary mask (pixel-centre coordinates, half-pixel edge points)"""
    P = np.pad(m.astype(np.uint8), 1)
    a, b, c, d = P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]     # tl, tr, br, bl
    case = a * 8 + b * 4 + c * 2 + d
    ys, xs = np.nonzero((case > 0) & (case < 15))
    # edge midpoints of cell (y, x) whose corners are pixels (y-1..y, x-1..x) in original coords
    T = lambda y, x: (x - .5, y - 1.)
    R = lambda y, x: (x, y - .5)
    B = lambda y, x: (x - .5, y)
    Lf = lambda y, x: (x - 1., y - .5)
    table = {1: [(Lf, B)], 2: [(B, R)], 3: [(Lf, R)], 4: [(T, R)], 5: [(Lf, T), (B, R)], 6: [(T, B)], 7: [(Lf, T)],
             8: [(T, Lf)], 9: [(T, B)], 10: [(T, R), (B, Lf)], 11: [(T, R)], 12: [(Lf, R)], 13: [(B, R)], 14: [(Lf, B)]}
    adj = {}
    for y, x in zip(ys, xs):
        for e0, e1 in table[case[y, x]]:
            p0, p1 = e0(y, x), e1(y, x)
            adj.setdefault(p0, []).append(p1); adj.setdefault(p1, []).append(p0)
    loops = []
    while adj:
        p0 = next(iter(adj)); loop = [p0]; prev = None; p = p0
        while True:
            nb = adj.get(p)
            if not nb: break
            q = nb.pop(0) if nb[0] != prev or len(nb) == 1 else nb.pop(1)
            if q in adj and p in adj[q]: adj[q].remove(p)
            if not adj[p]: del adj[p]
            prev, p = p, q
            if p == p0: break
            loop.append(p)
        if p0 in adj and not adj[p0]: del adj[p0]
        if len(loop) > 3: loops.append(loop)
    return loops


def rdp(pts, eps):
    pts = np.asarray(pts, float)
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; ab = b - a; L = np.hypot(*ab)
    q = pts - a; d = np.abs(ab[0] * q[:, 1] - ab[1] * q[:, 0]) / L if L > 1e-9 else np.hypot(*q.T)
    i = d.argmax()
    if d[i] > eps: return np.vstack([rdp(pts[:i + 1], eps)[:-1], rdp(pts[i:], eps)])
    return np.vstack([a, b])


def simplify_loop(loop, eps):
    P = np.asarray(loop, float)
    j = np.argmax(np.hypot(*(P - P[0]).T))      # split the loop at its far point so rdp has two open chains
    A = rdp(P[:j + 1], eps); B = rdp(np.vstack([P[j:], P[:1]]), eps)
    return np.vstack([A[:-1], B[:-1]])


def chaikin(P, n=2):
    for _ in range(n):
        Q = np.roll(P, -1, 0); P = np.empty((len(P) * 2, 2)); P[0::2] = .75 * np.roll(Q, 1, 0) + .25 * Q; P[1::2] = .25 * np.roll(Q, 1, 0) + .75 * Q
    return P


def trace_part(rgb, valid, k, eps=1.1, smooth=2, min_area=14, seed=0, merge_to=None):
    """rgb HxWx3 uint8, valid HxW bool. Returns layers lightest first."""
    X = rgb[valid].reshape(-1, 3).astype(float)
    C, lab = kmeans(X, k, seed=seed)
    L = np.full(valid.shape, -1); L[valid] = lab
    L = mode_filter(L, k, valid, 2)
    order = np.argsort(-(C @ [.3, .59, .11]))         # lightest first
    layers = []
    for j in order:
        m = (L == j)
        if m.sum() < min_area: continue
        m = dilate(m, 1) & dilate(valid, 0)            # overlap neighbours by a pixel: no seams
        loops = []
        for lp in marching(m):
            if len(lp) < 8: continue
            P = simplify_loop(lp, eps)
            if len(P) < 3: continue
            area = .5 * abs(np.dot(P[:, 0], np.roll(P[:, 1], 1)) - np.dot(P[:, 1], np.roll(P[:, 0], 1)))
            if area < min_area: continue
            loops.append([(round(float(x), 1), round(float(y), 1)) for x, y in chaikin(P, smooth)])
        if loops:
            c = C[j].clip(0, 255).astype(int)
            layers.append({'color': '#%02x%02x%02x' % tuple(c), 'loops': loops})
    return layers
