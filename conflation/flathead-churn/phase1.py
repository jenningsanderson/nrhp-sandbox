#!/usr/bin/env python3
"""Flathead churn phase 1: unmatched Tier A/B not in index (4 expected).
Per-target envelope = NRHP point +1km (targets span Kalispell-Essex-Big
Prairie ~70km; whole-county envelope recorded but not fetched whole,
Gallatin precedent). Latest Overture discovered via STAC at run start,
range-read GeoParquet, never Overpass. Metric EPSG:32612."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'pipeline'))
import overture_reader as ov
import yaml
from shapely.geometry import Point, mapping
from shapely.ops import transform as shp_transform
from pyproj import Transformer
TO_UTM = Transformer.from_crs("EPSG:4326", "EPSG:32612", always_xy=True)
TO_WGS = Transformer.from_crs("EPSG:32612", "EPSG:4326", always_xy=True)
refs = ['84002465', '88001093', '85003235', '94000877']  # queue order
q = {i['ref']: i for i in json.load(open(ROOT/'conflation/montana-review-queue.json'))['items']}
idx = yaml.safe_load(open(ROOT/'models/montana/flathead/index.yaml'))
claimed = {g: e['nrhpRefs'] for g, e in idx['models'].items()}
for r in refs:
    assert r not in {ref for e in idx['models'].values() for ref in e['nrhpRefs']}, r
pts = [(q[r]['lon'], q[r]['lat']) for r in refs]
utm = [TO_UTM.transform(x, y) for x, y in pts]
overall = [min(p[0] for p in utm)-1000, min(p[1] for p in utm)-1000,
           max(p[0] for p in utm)+1000, max(p[1] for p in utm)+1000]
corners = [TO_WGS.transform(x, y) for x, y in
           [(overall[0], overall[1]), (overall[2], overall[1]),
            (overall[2], overall[3]), (overall[0], overall[3])]]
overall_bbox = (min(c[0] for c in corners), min(c[1] for c in corners),
                max(c[0] for c in corners), max(c[1] for c in corners))
print('overall envelope+1km bbox (recorded, not fetched whole)', overall_bbox)
release = ov.overture_latest_release()
print('latest via STAC', release)
assert release == '2026-12-16.0', release

def utm_geom(g): return shp_transform(TO_UTM.transform, g)

out = {'release': release, 'overallEnvelope1kmBbox': overall_bbox,
       'expansionM': 1000, 'crs': 'WGS84 envelopes, metric EPSG:32612',
       'method': 'per-target NRHP point envelope +1km (Gallatin precedent; targets span ~70km)',
       'records': {}}
BCOLS = ["id", "names", "sources", "height", "num_floors", "subtype", "class",
         "facade_color", "facade_material", "roof_material", "roof_shape",
         "roof_color", "roof_height", "geometry", "bbox", "version"]
for r in refs:
    i = q[r]
    cx, cy = TO_UTM.transform(i['lon'], i['lat'])
    cs = [TO_WGS.transform(x, y) for x, y in
          [(cx-1000, cy-1000), (cx+1000, cy-1000), (cx+1000, cy+1000), (cx-1000, cy+1000)]]
    bbox = (min(c[0] for c in cs), min(c[1] for c in cs),
            max(c[0] for c in cs), max(c[1] for c in cs))
    rows, prov = ov.read_overture_type(release, "buildings", "building", bbox, BCOLS)
    addr, aprov = ov.read_overture_type(release, "addresses", "address", bbox,
        ["id", "number", "street", "unit", "postcode", "address_levels", "sources", "geometry", "bbox"])
    places, pprov = ov.read_overture_type(release, "places", "place", bbox,
        ["id", "names", "categories", "addresses", "sources", "geometry", "bbox"])
    print(r, i['name'], 'bbox', [round(v, 5) for v in bbox],
          'buildings', len(rows), 'addresses', len(addr), 'places', len(places))
    pu = utm_geom(Point(i['lon'], i['lat']))
    addresses = []
    for row in addr:
        g = ov.geom_from_row(row)
        if g is not None: addresses.append((row, g, utm_geom(g)))
    place_pts = []
    for row in places:
        g = ov.geom_from_row(row)
        if g is not None: place_pts.append((row, g, utm_geom(g)))
    def pname(row):
        n = row.get('names') or {}
        return n.get('primary') if isinstance(n, dict) else None
    cands = []
    for row in rows:
        g = ov.geom_from_row(row)
        if g is None: continue
        gu = utm_geom(g)
        d = pu.distance(gu)
        if d > 150: continue
        near_addr = sorted(
            ({'number': a.get('number'), 'street': a.get('street'),
              'distToFootprintM': round(gu.distance(agu), 1),
              'inside': bool(gu.contains(agu)), 'lonlat': [ag.x, ag.y]}
             for a, ag, agu in addresses if gu.distance(agu) <= 30),
            key=lambda x: x['distToFootprintM'])
        near_place = sorted(
            ({'name': pname(a), 'distToFootprintM': round(gu.distance(agu), 1),
              'inside': bool(gu.contains(agu)),
              'addresses': a.get('addresses')}
             for a, ag, agu in place_pts if gu.distance(agu) <= 30),
            key=lambda x: x['distToFootprintM'])
        cands.append({'gers': row['id'], 'distanceM': round(d, 2),
            'pointInside': bool(gu.contains(pu)), 'areaM2': round(gu.area, 1),
            'widthM': round(gu.bounds[2]-gu.bounds[0], 2),
            'depthM': round(gu.bounds[3]-gu.bounds[1], 2),
            'height': row.get('height'), 'num_floors': row.get('num_floors'),
            'subtype': row.get('subtype'), 'class': row.get('class'),
            'roof_shape': row.get('roof_shape'),
            'facade_material': row.get('facade_material'),
            'facade_color': row.get('facade_color'),
            'names': row.get('names'), 'sources': ov.source_summary(row),
            'geometry': mapping(g), 'centroid': [g.centroid.x, g.centroid.y],
            'alreadyInIndex': claimed.get(row['id']),
            'nearAddresses': near_addr[:6], 'nearPlaces': near_place[:6]})
    cands.sort(key=lambda c: c['distanceM'])
    near_pt_addr = sorted(
        ({'number': a.get('number'), 'street': a.get('street'),
          'distToNrhpM': round(pu.distance(agu), 1), 'lonlat': [ag.x, ag.y]}
         for a, ag, agu in addresses if pu.distance(agu) <= 250),
        key=lambda x: x['distToNrhpM'])
    near_pt_place = sorted(
        ({'name': pname(a), 'distToNrhpM': round(pu.distance(agu), 1),
          'addresses': a.get('addresses')}
         for a, ag, agu in place_pts if pu.distance(agu) <= 250),
        key=lambda x: x['distToNrhpM'])
    out['records'][r] = {
        'queue': {k: i.get(k) for k in ('ref', 'name', 'address', 'city', 'county',
            'lon', 'lat', 'tier', 'score', 'description', 'contributingBuildings',
            'certDate', 'nominationTextUrl', 'nominationPhotosUrl', 'nrhpUrl',
            'resourceType', 'boundaryType')},
        'queueCandidates': [{k: c.get(k) for k in ('gers', 'distanceM', 'name', 'alreadyMatched')}
                            for c in i.get('candidates', [])],
        'envelope1kmBbox': bbox, 'buildingsFetched': len(rows),
        'addressesFetched': len(addr), 'placesFetched': len(places),
        'provenance': {k: prov.get(k) for k in ('part_files', 'row_groups_read', 'row_groups_total', 'bytes_transferred', 'http_requests')},
        'candidates': cands[:12], 'nearAddressesToPoint': near_pt_addr[:15],
        'nearPlacesToPoint': near_pt_place[:15]}
    for c in cands[:8]:
        nm = (c['names'] or {}).get('primary') if isinstance(c['names'], dict) else None
        print(' ', c['gers'][:8], 'd', c['distanceM'], 'in', c['pointInside'],
              'area', c['areaM2'], c['widthM'], 'x', c['depthM'], 'h', c['height'],
              'fl', c['num_floors'], c['subtype'], c['class'], 'name', nm,
              'src', [s.get('dataset') for s in c['sources']],
              'claimed', c['alreadyInIndex'],
              'addr', [(a['number'], a['street'], a['distToFootprintM'], a['inside']) for a in c['nearAddresses'][:3]],
              'place', [(p['name'], p['distToFootprintM'], p['inside']) for p in c['nearPlaces'][:3]])
    print(' addrNearPoint', [(a['number'], a['street'], a['distToNrhpM']) for a in near_pt_addr[:8]])
    print(' placeNearPoint', [(p['name'], p['distToNrhpM']) for p in near_pt_place[:8]])
Path(__file__).with_name('phase1.json').write_text(json.dumps(out, indent=1, default=str))
print('wrote phase1.json')
