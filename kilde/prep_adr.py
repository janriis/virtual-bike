# House numbers for "ride to an address": adresser_osm.json (OpenStreetMap, addr:street + addr:housenumber) -> adr.json {street: [number, x, y, ...]}, x and y in decimetres
import json, re, collections
from geo import xy
X0, Y0, X1, Y1 = json.load(open('town.json'))['rect']; out = collections.defaultdict(dict)
for street, nr, lat, lon in json.load(open('adresser_osm.json'))['adresser']:
    x, y = xy(dict(lat=lat, lon=lon))
    if X0 + 20 < x < X1 - 20 and Y0 + 20 < y < Y1 - 20: out[' '.join(street.split())].setdefault(nr.replace(' ', '').upper(), (round(x * 10), round(y * 10)))
key = lambda n: (int((re.match(r'\d+', n) or [0])[0]), n)
json.dump({s: [v for n in sorted(a, key=key) for v in (n, *a[n])] for s, a in sorted(out.items())}, open('adr.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('streets', len(out), 'addresses', sum(map(len, out.values())))
