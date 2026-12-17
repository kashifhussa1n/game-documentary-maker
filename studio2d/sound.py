"""Synthesised sound bed for the style test (no samples)."""
import numpy as np, wave
SR = 48000; T = 18.0; N = int(SR * T); rs = np.random.RandomState(7); t = np.arange(N) / SR
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1)) ** 6) / (1 + (f / hi) ** 6); return np.fft.irfft(X * g, len(x))
def env(*k): return np.interp(t, [a for a, _ in k], [b for _, b in k])
nz = rs.randn(N); L = np.zeros(N); R = np.zeros(N)
# fire: rumble + crackle
roar = band(nz, 60, 420) * .9 * (1 + .25 * np.interp(t, np.arange(0, T + .2, .13), rs.randn(len(np.arange(0, T + .2, .13)))))
roar /= np.abs(roar).max(); e = env((0, .5), (4.2, .5), (4.3, .25), (12, .25), (12.3, .12), (14, .25), (15.0, .3), (15.1, 1.), (17.4, .8), (18, 0))
L += roar * e * .35; R += np.roll(roar, 900) * e * .35
for _ in range(420):
    p = rs.randint(0, N - 3000); n = rs.randint(120, 900); s = rs.randn(n) * np.exp(-np.arange(n) / (n * .16)) * rs.uniform(.03, .2); a = rs.rand()
    L[p:p + n] += s * a * e[p]; R[p:p + n] += s * (1 - a) * e[p]
wind = band(rs.randn(N), 200, 900); wind /= np.abs(wind).max(); w = .10 * (1 + .6 * np.sin(t * .9)); L += wind * w; R += np.roll(wind, 4000) * w
# drone and rising strings
def tone(f, e, det=.6, h=(1, .5, .3, .2)):
    o = 0
    for k, a in enumerate(h): o = o + a * (np.sin(2 * np.pi * f * (k + 1) * t) + np.sin(2 * np.pi * (f * (k + 1) + det) * t + k))
    return o * e
D = tone(55, env((0, 0), (2, .06), (8, .08), (12, .1), (13, .0), (14, .05), (15.05, .16), (17.5, .1), (18, 0))) + tone(65.4, env((0, 0), (4.5, .03), (8.4, .05), (12, .05), (12.4, 0), (15, 0), (15.1, .1), (18, 0))) + tone(82.4, env((0, 0), (6, .02), (8, .04), (12, .02), (15, 0), (15.1, .08), (18, 0)))
L += D * .55; R += D * .55
for i, f in enumerate((220, 233, 261.6, 311)):
    s = tone(f, env((0, 0), (5.2 + i * .3, 0), (8.2, .012), (8.5, .004), (12.2, .006), (13.5, .02), (13.9, .03), (14., 0), (18, 0)), 1.5, (1, .4, .2)); L += s * (.4 + .2 * i / 3); R += s * (.6 - .2 * i / 3)
def hit(at, g=1., f0=120, dur=1.4):
    p = int(at * SR); n = min(int(dur * SR), N - p); q = np.arange(n) / SR
    s = np.sin(2 * np.pi * (f0 * .28 * q + f0 * .09 * (1 - np.exp(-q * 14)))) * np.exp(-q * 3.2) + band(rs.randn(n), 40, 1800) * np.exp(-q * 9) * .5
    L[p:p + n] += s * g; R[p:p + n] += s * g
def whoosh(at, d=.35, g=.4, lo=300, hi=2600):
    p = int(at * SR); n = int(d * SR); s = band(rs.randn(n), lo, hi) * np.sin(np.pi * np.arange(n) / n) ** 2; L[p:p + n] += s * g; R[p:p + n] += s * g * .8
for a, g in ((2.35, .9), (8.35, .25), (10.6, .4), (12.78, .7), (15.05, 1.2)): hit(a, g)
for a in (6.2, 12.6, 14.7): whoosh(a)
whoosh(14.92, .2, .9, 500, 5000)
for k in range(5):
    hit(5.6 + k * .62, .22, 70, .5); hit(5.6 + k * .62 + .18, .14, 60, .5)     # heartbeat
m = np.stack([L, R], 1); fi = np.minimum(1, np.minimum(t / .3, (T - t) / .5))[:, None]; m = np.tanh(m * fi * 1.1); m *= .89 / np.abs(m).max()
w = wave.open('sound.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype('<i2').tobytes()); w.close()
