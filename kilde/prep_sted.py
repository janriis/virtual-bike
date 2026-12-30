# Places one can ride to: the shops, banks, hospital, station ... of the tour (scene.json, town.json) + named public places in steder_osm.json
# -> sted.json [id, name, category, x, y (dm), street and number of the nearest address]. The categories and their Danish and English words are CATS in web/main.js.
# The tour's own places come first, because they are checked against Street View. A shop from OpenStreetMap is left out where the tour shows another shop.
import json, math, os, re, collections, unicodedata
from geo import xy
HERE = os.path.dirname(os.path.abspath(__file__))      # geo_sq moves to its own folder when imported
S = json.load(open('scene.json')); T = json.load(open('town.json')); X0, Y0, X1, Y1 = T['rect']; adr = json.load(open('adr.json'))
CAT = {}
for cat, types in dict(hospital='hospital', station='station halt', laege='clinic doctors health physiotherapist hearing_aids medical_supply massage', tandlaege='dentist dental_technician', dyrlaege='veterinary', apotek='apotek pharmacy',
    supermarked='supermarket convenience kiosk', bager='bakery', mad='deli butcher seafood greengrocer madvarer confectionery slik wine alcohol health_food', spisested='restaurant fast_food', cafe='cafe', bar='bar nightclub', is_='ice_cream', bank='bank',
    skole='school college education', boernehave='kindergarten', kirke='place_of_worship church', museum='museum', galleri='gallery art', teater='theatre', biograf='cinema', bibliotek='library', kultur='community_centre events_venue radio newspaper social_facility', politi='police',
    kommune='townhall courthouse employment_agency government', brand='fire_station', tank='fuel', hotel='hotel hostel guest_house camp_site', sport='sports_centre stadium golf_course fitness fitness_centre', havn='marina', park='park dog_park picnic_site', sevaerdighed='attraction theme_park zoo water_tower ruins historic manor factory',
    toej='toj clothes sko shoes baby_goods', frisoer='frisor hairdresser beauty tattoo', genbrug='genbrug charity second_hand', byggemarked='doityourself garden_centre car_parts agrarian', elektronik='electronics mobil mobile_phone appliance', optiker='optiker', smykker='smykker jewelry jewellery watches',
    bil='car car_rental driving_school', kirkegaard='cemetery', genbrugsplads='recycling', kontor='office company neutral estate_agent insurance it accountant lawyer', butik='generic gave gift houseware variety_store chemist sports bicycle books toys pet bed furniture kitchen interior_decoration bag perfumery craft shop music wool optician').items():
    for t in types.split(): CAT[t] = cat.rstrip('_')
CAT['optician'] = 'optiker'
NAMED = {'Falsters Minder': 'museum', 'Nykøbing F Teater': 'teater', 'Voss & Keller - Galleri': 'galleri', 'Galleri Finnermann': 'galleri', 'Galleri Peter Pitsch': 'galleri', 'Proink': 'frisoer', 'HøreCenter': 'laege', 'Maskens Hus': 'teater', 'Nykøbing F. Vandtårn': 'sevaerdighed', 'Psykiatrien': 'hospital', 'Ham og Hende': 'butik', 'Helsam': 'butik', 'Art in Inks': 'frisoer', 'Inksane Studio': 'frisoer', 'Billie Jean Bar': 'cafe'}
SKIP = {'Sygehuset, fløj fra 2018', 'Ny sengebygning', 'Sygehuset, Fjordvej', 'Nykøbing Vandtårn', 'Retterplads', 'Evolutionære Vildskud', 'Løftemaskiner', 'Vandløftemaskiner', 'Krigsmaskiner', 'Fængsel og straf', 'Technologiparken', 'gravhøj', '8622 Nyk. F. Herningvej / Århusvej', 'Provi Aps', 'Silvan', 'Lergravsbroen', 'Nordic Sugar'}
norm = lambda s: re.sub(r'[^a-z0-9æøå]', '', s.lower()); alike = lambda a, b: norm(a) in norm(b) or norm(b) in norm(a); dist = lambda p, q: math.dist(p[2:4], q[2:4]); P = []
def add(name, cat, x, y):
    if name not in SKIP and X0 + 20 < x < X1 - 20 and Y0 + 20 < y < Y1 - 20: P.append((name, cat, x, y))
for p in S['pois'] + T['pois']:
    if p.get('type') == 'apartments' or any(q[0] == p['name'] and math.dist(q[2:4], (p['x'], p['y'])) < 60 for q in P): continue
    add(p['name'], NAMED.get(p['name']) or CAT.get(p.get('type')) or {'mad': 'spisested', 'kultur': 'kultur', 'bank': 'bank', 'apotek': 'apotek', 'genbrug': 'genbrug'}.get(p['kind'], 'butik'), p['x'], p['y'])
own = list(P)
PUBLIC = 'hospital station clinic dentist school college kindergarten place_of_worship museum gallery theatre cinema library community_centre events_venue social_facility police townhall courthouse fire_station fuel hotel hostel guest_house camp_site sports_centre stadium golf_course marina park dog_park picnic_site attraction theme_park zoo cemetery recycling car_rental'.split()
TRADE = 'restaurant fast_food cafe bar nightclub ice_cream bank pharmacy'.split()
for name, t, lat, lon in json.load(open('steder_osm.json'))['steder']:
    x, y = xy(dict(lat=lat, lon=lon)); vals = [t[k] for k in ('railway', 'amenity', 'tourism', 'leisure', 'landuse', 'healthcare') if k in t]; ty = next((v for v in vals if v in PUBLIC), None); trade = t.get('shop') or next((v for v in vals if v in TRADE), None)
    if name == 'Regionshuset' or name == 'Jobcenter Guldborgsund': ty = 'government'
    if not (ty or trade): continue
    cat = CAT.get(ty or trade, 'butik'); q = (name, cat, x, y)
    if any(dist(p, q) < 150 and alike(p[0], name) for p in P) or any(dist(p, q) < (60 if p[1] == cat else 0) for p in own if ty) or trade and any(dist(p, q) < 25 for p in own): continue
    add(*q)
import sys; sys.path.insert(0, 'web')
from geo_sq import squares
for n, r in squares: add(n, 'torv', sum(p[0] for p in r) / len(r), sum(p[1] for p in r) / len(r))
A = [(s, v[i], v[i + 1] / 10, v[i + 2] / 10) for s, v in adr.items() for i in range(0, len(v), 3)]
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', s.lower().replace('æ', 'ae').replace('ø', 'oe').replace('å', 'aa')).encode('ascii', 'ignore').decode()).strip('-')
near = [min(A, key=lambda a: math.dist(a[2:], p[2:4])) for p in P]; many = collections.Counter(slug(p[0]) for p in P); used = set(); out = []
for p, a in zip(P, near):
    k = slug(p[0]); k = k if many[k] == 1 else k + '-' + slug(a[0] + ' ' + a[1]); assert k and k not in used, (k, p); used.add(k); out.append([k, p[0], p[1], round(p[2] * 10), round(p[3] * 10), a[0], a[1]])
json.dump(out, open(HERE + '/sted.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('places', len(out), 'from the tour', len(own), dict(collections.Counter(p[2] for p in out).most_common()))
