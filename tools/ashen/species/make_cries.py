"""Cries of the Cinderhall species that have a `cry` line in their species.py: stock cry samples reworked (slowed or
sped up, layered, faded), the way the hack's music and sound effects are made. Each layer is
    (stock sample, speed, start in seconds, volume, fade-in samples, fade-out samples[, seconds of the source used])
`cry_drive=1.8` in species.py lifts a cry that measures quiet (its loudest tenth of a second under about 0.23, where
the stock cries' median is 0.35): the peaks are rounded off before the level is set, so the body of the cry comes up.
Writes sound/direct_sound_samples/cries/<folder>.wav (8-bit mono, 10512 Hz); the build turns it into the .bin.
    python3 tools/ashen/species/make_cries.py [REPO] [name ...]        (needs numpy; re-runnable)"""
import sys, os, wave, importlib.util
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
def is_repo(d): return os.path.isfile(os.path.join(d, 'include', 'constants', 'species.h'))   # a species name can be a folder too
REPO = args[0] if args and is_repo(args[0]) else os.path.abspath(os.path.join(HERE, '..', '..', '..'))
NAMES = [a for a in args if not is_repo(a)]
CR = os.path.join(REPO, 'sound', 'direct_sound_samples', 'cries')
RATE = 10512

def species(name):
    spec = importlib.util.spec_from_file_location('species_' + name, os.path.join(HERE, name, 'species.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.SPECIES

def load(n):
    w = wave.open(os.path.join(CR, n + '.wav')); assert w.getnchannels() == 1 and w.getsampwidth() == 1, n
    a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.uint8).astype(np.float64)
    return (a - 128.0) / 128.0, w.getframerate()

def speed(a, rate, factor):
    """play `a` (recorded at `rate`) at `factor` x speed, resampled to RATE"""
    n = int(len(a) * RATE / (rate * factor))
    return np.interp(np.arange(n) * (rate * factor / RATE), np.arange(len(a)), a)

def fade(a, n_in=0, n_out=0):
    a = a.copy(); n_in = min(n_in, len(a)); n_out = min(n_out, len(a))
    if n_in: a[:n_in] *= np.linspace(0, 1, n_in)
    if n_out: a[-n_out:] *= np.linspace(1, 0, n_out)
    return a

def make(name):
    sp = species(name)
    layers = []
    for layer in sp['cry']:
        src, factor, start, vol, f_in, f_out = layer[:6]
        a, rate = load(src)
        if len(layer) > 6: a = a[:int(layer[6] * rate)]
        layers.append((int(start * RATE), fade(speed(a, rate, factor), f_in, f_out) * vol))
    out = np.zeros(max(o + len(a) for o, a in layers))
    for o, a in layers: out[o:o + len(a)] += a
    out = fade(out, 0, 300)
    if sp.get('cry_drive'):        # a peaky cry sounds quiet beside the stock ones: round its peaks off (soft, no clipping)
        out = np.tanh(out / np.abs(out).max() * sp['cry_drive'])
    out *= 0.92 / np.abs(out).max()
    pcm = np.clip(np.round(out * 127 + 128), 0, 255).astype(np.uint8)
    dst = os.path.join(CR, sp['folder'] + '.wav')
    w = wave.open(dst, 'wb'); w.setnchannels(1); w.setsampwidth(1); w.setframerate(RATE); w.writeframes(pcm.tobytes()); w.close()
    q = RATE // 8          # eighth-of-a-second loudness profile: the cry's shape without hearing it
    print('%-9s %5d samples %.2f s  rms %.3f  shape %s' % (sp['folder'], len(pcm), len(pcm) / RATE, np.sqrt((out ** 2).mean()),
          ' '.join('%.2f' % np.sqrt((out[i:i + q] ** 2).mean()) for i in range(0, len(out), q))))

if __name__ == '__main__':
    names = NAMES or sorted(d for d in os.listdir(HERE) if os.path.exists(os.path.join(HERE, d, 'species.py')))
    for n in names:
        if species(n).get('cry'): make(n)
