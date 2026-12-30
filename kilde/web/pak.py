# Packs the tour's data for index.html without losing anything; unpak.js turns it back into window.DATA before main.js starts.
# Hand-built houses (town.hand) are lists of quads in whole centimetres. Each corner is stored as the step from the corner before it,
# column by column, as varints, and then deflated: about an eighth of the same numbers as text.
import base64, json, zlib
import numpy as np

QUADS = [('w', 1), ('r', 1), ('b', 1), ('s', 5)]           # list in a house: numbers in front of the 12 corner coordinates
CHUNK = 64                                                 # about this many houses in each piece, so that a changed house only changes its own piece in git
text = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':')).encode()
pack = lambda b: base64.b64encode(zlib.compress(b, 9)).decode()


def varint(a):
    z = np.where(a < 0, -2 * a - 1, 2 * a); n = np.ones(len(z), np.int64)
    for k in range(1, 5): n += z >= 1 << 7 * k
    k = np.arange(5); b = (z[:, None] >> 7 * k & 127) | np.where(k < n[:, None] - 1, 128, 0)
    return b[k < n[:, None]].astype(np.uint8).tobytes()


def steps(l, k0):
    a = np.array(l, np.int64).reshape(-1, k0 + 12); p = a[:, k0:].reshape(-1, 4, 3); q = p.copy()
    q[1:, 0] = p[1:, 0] - p[:-1, 0]; q[:, 1] = p[:, 1] - p[:, 0]; q[:, 2] = p[:, 2] - p[:, 1]; q[:, 3] = p[:, 3] - p[:, 2] - p[:, 0] + p[:, 1]
    return np.concatenate([a[:, :k0], q.reshape(-1, 12)], 1)


def fits(l, k0): return isinstance(l, list) and len(l) > 0 and len(l) % (k0 + 12) == 0 and all(type(v) is int and abs(v) < 1 << 28 for v in l)


def houses(hand):
    """Pieces of [length of the text, 4 bytes][text][varints]. In the text a packed list is replaced by its number of quads; a list that does not fit the pattern stays as it is."""
    out, part = [], []
    def flush():
        if not part: return
        body, small = b'', [dict(h) for h in part]
        for k, k0 in QUADS:
            m = [steps(h[k], k0) for h in part if fits(h.get(k), k0)]
            for h in small:
                if fits(h.get(k), k0): h[k] = len(h[k]) // (k0 + 12)
            if m: body += varint(np.concatenate(m).T.ravel())
        t = text(small); out.append(pack(len(t).to_bytes(4, 'little') + t + body)); part.clear()
    for h in hand:
        part.append(h)
        if zlib.crc32(text(h['o'])) % CHUNK == 0: flush()
    flush(); return out


def pak(data):
    d = dict(data); town = dict(d['town']); glb = []
    def model(p):
        head, b = p['glb'].split(',', 1); assert head == 'data:model/gltf-binary;base64'
        glb.append(pack(base64.b64decode(b))); return {**p, 'glb': len(glb) - 1}
    d['people'] = [model(p) for p in d['people']]
    if d['rider']: d['rider'] = model(d['rider'])
    hand = town.pop('hand'); d['town'] = town
    plain = {k: d.pop(k) for k in ('mat', 'tex')}          # pictures are already compressed
    plain['masks'] = [p.pop('mask') for p in d['people'] + ([d['rider']] if d['rider'] else [])]
    return dict(plain=plain, rest={k: pack(text(v)) for k, v in d.items()}, hand=houses(hand), glb=glb)
