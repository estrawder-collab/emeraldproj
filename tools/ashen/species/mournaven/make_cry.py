"""The mourning crow's cry: a rework of two stock cries (as the hack's music and sound effects are).
A caw slowed to three quarters speed, a fainter second caw, and a hollow moan underneath that fades out.
    python3 tools/ashen/species/mournaven/make_cry.py [REPO]        (needs numpy; re-runnable)"""
import sys, os, wave
import numpy as np
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
CR = os.path.join(REPO, 'sound/direct_sound_samples/cries')
RATE = 10512
def load(n):
    w = wave.open(os.path.join(CR, n + '.wav')); assert w.getnchannels() == 1 and w.getsampwidth() == 1
    a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.uint8).astype(np.float64)
    return (a - 128.0) / 128.0, w.getframerate()
def speed(a, rate, factor):
    """play `a` (recorded at `rate`) at `factor` x speed, resampled to RATE."""
    n = int(len(a) * RATE / (rate * factor))
    x = np.arange(n) * (rate * factor / RATE)
    return np.interp(x, np.arange(len(a)), a)
def fade(a, n_in=0, n_out=0):
    a = a.copy()
    if n_in: a[:n_in] *= np.linspace(0, 1, n_in)
    if n_out: a[-n_out:] *= np.linspace(1, 0, n_out)
    return a
caw, r1 = load('murkrow'); moan, r2 = load('duskull')
c1 = fade(speed(caw, r1, 0.75), 20, 600)
c2 = fade(speed(caw, r1, 0.66), 20, 1500) * 0.55
m = fade(speed(moan, r2, 0.55), 1200, 3500) * 0.6
off2 = int(0.50 * RATE); offm = int(0.18 * RATE)
n = max(len(c1), off2 + len(c2), offm + len(m))
out = np.zeros(n)
out[:len(c1)] += c1
out[off2:off2 + len(c2)] += c2
out[offm:offm + len(m)] += m
out = fade(out, 0, 400)
out *= 0.92 / np.abs(out).max()
pcm = np.clip(np.round(out * 127 + 128), 0, 255).astype(np.uint8)
dst = os.path.join(CR, 'mournaven.wav')
w = wave.open(dst, 'wb'); w.setnchannels(1); w.setsampwidth(1); w.setframerate(RATE); w.writeframes(pcm.tobytes()); w.close()
print(dst, len(pcm), 'samples', round(len(pcm) / RATE, 2), 's  peak', np.abs(out).max().round(2), 'rms', np.sqrt((out ** 2).mean()).round(3))
# quarter-second RMS profile (to see the shape without hearing it)
q = RATE // 8
print('rms/8th s:', ' '.join('%.2f' % np.sqrt((out[i:i + q] ** 2).mean()) for i in range(0, len(out), q)))
