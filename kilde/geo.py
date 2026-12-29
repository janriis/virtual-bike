import json, math
LAT0, LON0 = 54.76776, 11.86742
MX = 111320*math.cos(math.radians(LAT0)); MY = 110574
def xy(p): return ((p['lon']-LON0)*MX, (p['lat']-LAT0)*MY)
def load(path='torvet_osm.json'):
    return json.load(open(path))['elements']
def rings(e):
    """outer rings (list of xy lists) for way or multipolygon relation"""
    if e['type']=='way':
        return [[xy(p) for p in e['geometry']]]
    out=[]
    if e['type']=='relation':
        segs=[[xy(p) for p in m['geometry']] for m in e['members'] if m['type']=='way' and m.get('role')!='inner' and 'geometry' in m]
        # stitch
        while segs:
            r=segs.pop(0)
            ch=True
            while ch and r[0]!=r[-1]:
                ch=False
                for i,s in enumerate(segs):
                    if s[0]==r[-1]: r+=s[1:]; segs.pop(i); ch=True; break
                    if s[-1]==r[-1]: r+=s[::-1][1:]; segs.pop(i); ch=True; break
            out.append(r)
    return out
