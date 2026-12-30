"""Masker til menneskerne: hvilke dele af billedet er jakke (rød), bukser (grøn) og hud (blå). Siden bruger dem til at give hver person eget tøj.
Kør:  python3 folk.py   → people/<navn>_m.webp og rider_m.webp"""
import json, struct, io, glob, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, median_filter
V = os.path.dirname(os.path.abspath(__file__)) + '/'
# farven (sRGB 0-1) på jakke og bukser i hver models billede
TOEJ = dict(kvinde1=((.03, .15, .15), (.13, .30, .46)), kvinde2=((.92, .66, .08), (.06, .07, .12)), kvinde3=((.78, .05, .17), (.02, .13, .19)), mand1=((.02, .05, .16), (.80, .69, .60)), mand2=((.63, .60, .54), (.19, .21, .26)), rider=((.98, .46, .12), (.07, .19, .31)))
def image(f):
    b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); v = j['bufferViews'][j['images'][0]['bufferView']]; o = 28 + n + v.get('byteOffset', 0); return Image.open(io.BytesIO(b[o:o + v['byteLength']])).convert('RGB')
def lab(c): c = np.asarray(c, float) ** 2.2; m = np.array([[.4122, .5363, .0515], [.2119, .6807, .1074], [.0883, .2817, .6300]]); l = np.cbrt(c @ m.T); return l @ np.array([[.2105, .7936, -.0041], [1.978, -2.4286, .4506], [.0259, .7828, -.8087]]).T
for f in sorted(glob.glob(V + 'people/*.glb')) + [V + 'rider.glb']:
    k = os.path.basename(f)[:-4]; a = np.stack([median_filter(np.asarray(image(f))[..., i], 3) for i in range(3)], -1) / 255.; L = lab(a); M = []
    d = [np.sqrt(((L - lab(c)) * (.45, 1.5, 1.5)) ** 2 @ np.ones(3)) for c in TOEJ[k]]; skin = np.sqrt(((L - lab((.86, .60, .52))) * (.35, 1.3, 1.3)) ** 2 @ np.ones(3)); best = np.minimum(np.minimum(*d), skin)
    for q, lim in zip([*d, skin], (.105, .105, .085)): M.append(np.clip((lim - q) / .03, 0, 1) * np.clip((best + .02 - q) / .02, 0, 1))
    M = np.stack([gaussian_filter(m, .8) for m in M], -1); print(k, 'jakke, bukser, hud:', M.mean((0, 1)).round(2)); Image.fromarray((M * 255).astype(np.uint8)).resize((512, 512), Image.LANCZOS).save(f[:-4] + '_m.webp', quality=80, method=6)
