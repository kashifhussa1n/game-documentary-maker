"""The pilot's lighting and acting helpers (from projects/ghost_of_sparta/ghost.py), shared so every
project can use them:  from pilotkit import *   (after studio2d is on sys.path).
See .claude/skills/game-story-video/reference/pilot_quality.md."""
import math
import skia
from ink2d import Light, linear, radial, mixc, clamp, noise
from film import full


def mul(p): return (full(p), skia.BlendMode.kMultiply)


# light passes for person(): (draw, blend, alpha)
def WARM(f=1.): return (full(linear(0, 0, 1920, 0, [('#ffb060', .9 * f), ('#ff9a50', .1), ('#241a5a', .8)], [0, .45, 1.])), skia.BlendMode.kSoftLight, .9)
def COLDWARM(f=1.): return (full(linear(0, 0, 1920, 0, [('#2a2260', .75), ('#ff9a50', .1), ('#ffb060', .95 * f)], [0, .5, 1.])), skia.BlendMode.kSoftLight, .85)
def FLOOR(a=.8, y=300): return (full(linear(0, y, 0, 1080, [('#000000', 0.), ('#0e0618', a)])), skia.BlendMode.kMultiply, .85)
def SUNL(): return (full(linear(1920, 0, 0, 1080, [('#fff2c0', .85), ('#ffffff', .05), ('#5a4a9a', .55)], [0, .5, 1.])), skia.BlendMode.kSoftLight, .8)
def MOON(): return (full(linear(0, 0, 0, 1080, [('#b8d8ff', .6), ('#304a90', .25), ('#0a0c24', .8)], [0, .45, 1.])), skia.BlendMode.kSoftLight, .85)
def FIREUP(f=1.): return (full(linear(0, 1080, 0, 0, [('#ffa040', .95 * f), ('#ff8a30', .2), ('#140a3a', .85)], [0, .4, 1.])), skia.BlendMode.kSoftLight, .95)
def HALO(x=960, y=1100, r=1200, f=1.): return (full(radial(x, y, r, '#ff8a3a', .95 * f, '#2a1a66', .7)), skia.BlendMode.kSoftLight, .9)

# scene lights (key, shade, rim, ink, direction, rim alpha, flicker)
def L_DAY(d=(-.7, -.6)): return Light('#ffffff', '#8a7fb0', '#fff4cf', '#20121a', d, .85)
def L_FIRE(f, d=(-.82, -.45)): return Light(mixc('#e9b59a', '#ffcaa2', f), '#574a86', '#ffb45a', '#170c17', d, .95, f)
def L_MOON(d=(-.6, -.75)): return Light('#9fb4d8', '#3f4a86', '#cfe6ff', '#0e0f22', d, .8)
def L_DUST(d=(.6, -.7)): return Light('#f0c098', '#6a4a70', '#ffd890', '#1c0e14', d, .9)
def L_TEMPLE(d=(-.3, -.9)): return Light('#9aa8d0', '#3c4274', '#d8e8ff', '#0c0e20', d, .7)


def flick(t, s=0): return .82 + .12 * noise(t * 5.2, 3 + s) + .06 * noise(t * 13, 9 + s)


def talk(T, words, g=1.):
    """mouth opening at global time T from word timings [{'w','s','e'}, ...] (only the speaker's words)"""
    o = 0.
    for w in words:
        if not w['s'] - .04 <= T <= w['e'] + .06: continue
        n = max(1, round(len(w['w']) / 3)); d = max(.12, w['e'] - w['s']); u = (T - w['s']) / d
        o = max(o, abs(math.sin(math.pi * clamp(u) * n)) ** .7 * (.75 + .25 * noise(T * 9, 3)))
    return g * o


def hit_shake(t, at, amp=24, decay=5., fx=70, fy=82):
    """camera kick after an impact at local time `at`: returns (dx, dy)"""
    d = t - at
    if d <= 0: return 0., 0.
    k = math.exp(-d * decay); return amp * k * math.sin(d * fx), amp * k * math.sin(d * fy + 1)
