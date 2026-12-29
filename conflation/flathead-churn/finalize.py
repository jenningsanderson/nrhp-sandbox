#!/usr/bin/env python3
"""Finalize Flathead churn: index finished/held + REVIEW.md per building.
No manifest/site/push (coordinator)."""
import yaml, hashlib, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
idx_path = ROOT/'models/montana/flathead/index.yaml'
idx = yaml.safe_load(open(idx_path))
info = {
 '84002465': {'eave': 3.0, 'total': 5.7, 'status': 'finished',
   'scores': {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3},
   'iter': ['render1 SE view: west clapboard addition hidden behind log bands, porch door behind centre post',
            'render2 addition proud + windows on addition face, lower branch rail added',
            'render3 JUDGE same-agent: clapboard south face over log bands, door shifted off post'],
   'gaps': ['Studio (contributing #2, separate footprint likely 493 Grist Rd) not modeled - matched lodge only',
            'Footprint rectangle 20.7x11.1m includes addition/porch; no dimensions in Section 7, plan proportions from photo',
            'North elevation fenestration inferred; log colour from B/W photos']},
 '88001093': {'eave': 5.35, 'total': 7.75, 'status': 'held',
   'scores': {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 3.5, 'footprintFit': 2},
   'iter': ['render1 SE view: east porch screen solid dark, joist ends chunky',
            'render2 porch screen mullions added, joists slimmed',
            'render3 JUDGE same-agent: east gable window + chink lines added; footprint-fit 2/5 (<2.5) demotes to held despite form pass'],
   'gaps': ['HELD: footprint 15.9x8.5m/128.2m2 vs 19x27ft core+porch; evidence form at true size centred in footprint, excluded from manifest pending footprint split/rematch',
            'Log stable (contributing #2, south footprint 650c6046) not modeled',
            'Porch screen rhythm simplified; colours from B/W photos']},
 '85003235': {'eave': 6.85, 'total': 10.7, 'status': 'finished',
   'scores': {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 3.5},
   'iter': ['render1 W view: shed dormers buried slits in roof slope, east chimney grey tower, half-timber sparse',
            'render2 dormers proud/taller, chimney brick, half-timber rails added',
            'render3 JUDGE same-agent: rails shortened/angled to follow facade (were floating over stepped west wall)'],
   'gaps': ['Clipped gable ends approximated by long-ridge hip prism',
            'Half-timber pattern simplified to rails/verticals; sign lettering not modeled',
            'Fire escapes simplified platforms at gable ends; east entrance porch partly behind footprint step']},
 '94000877': {'eave': 3.05, 'total': 6.75, 'status': 'finished',
   'scores': {'massingRoof': 3.5, 'openingsBays': 4, 'features': 4, 'materials': 3.5, 'footprintFit': 3.5},
   'iter': ['render1 S view: cross-gable swallowed by main roof, diagonal siding solid, CONOCO band + attic window hidden',
            'render2 cross-gable ridge raised, band lowered, diagonal boards widened (read as vertical stripes)',
            'render3 JUDGE same-agent: true elevation diagonal quads, band visible, attic window moved proud of gable plane'],
   'gaps': ['CONOCO letter outline modeled as band only, no lettering',
            'North elevation fenestration inferred; brick colour from B/W photos',
            'Cross-gable/main-roof valley simplified']}}
for key, e in idx['models'].items():
    ref = e['nrhpRefs'][0]
    if ref not in info:
        continue
    meta = e['metadata']; nrhp = meta['nrhp']
    p = ROOT/f'models/montana/flathead/models-by-gers/{key}.gltf'
    data = p.read_bytes(); sha = hashlib.sha256(data).hexdigest()
    json.loads(data)  # glTF parses
    held = info[ref]['status'] == 'held'
    e.update({'status': info[ref]['status'], 'publishable': not held,
              'held': held, 'heldRefs': [ref] if held else [],
              'modelFile': f'models-by-gers/{key}.gltf',
              'modelPath': f'models/montana/flathead/models-by-gers/{key}.gltf',
              'bytes': len(data), 'sha256': sha})
    if not held:
        e['heldReason'] = None
        e['web'] = [{'ref': ref, 'name': nrhp['name'], 'city': nrhp['city'],
                     'county': 'Flathead', 'address': nrhp['address'],
                     'lon': nrhp['lon'], 'lat': nrhp['lat'], 'gers': key,
                     'manual': True, 'assumptive': True,
                     'eave': info[ref]['eave'], 'total': info[ref]['total'],
                     'bytes': len(data), 'path': e['modelPath'], 'iterations': 3,
                     'gaps': info[ref]['gaps'],
                     'materials': {'text': nrhp['nominationTextUrl'],
                                   'photos': nrhp['nominationPhotosUrl'],
                                   'asset': nrhp['nrhpUrl']}}]
    else:
        e['web'] = []
    meta['model'] = {'status': info[ref]['status'], 'file': e['modelPath'],
                     'bytes': len(data), 'sha256': sha, 'iterations': 3,
                     'eaveHeightM': info[ref]['eave'], 'totalHeightM': info[ref]['total'],
                     'script': f'pipeline/manual/{ref}.py',
                     'review': f'pipeline/manual-review/{ref}-REVIEW.md',
                     'reviewer': 'same-agent critical judge second pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
                     'scores': info[ref]['scores'], 'gaps': info[ref]['gaps']}
    meta['held'] = held
    if held:
        meta['heldReason'] = e['heldReason']
    meta['provenance'].update({
        'method': 'MANUAL bespoke from nomination text read + photo pages viewed, rooted in latest Overture 2026-12-16.0 footprint (Schoenberger evidence-form centred in oversize footprint, held), render-vs-photo iteration x3 incl same-agent critical judge pass; no generic generator, no photo textures',
        'iterations': info[ref]['iter'],
        'renders': [f'pipeline/manual-review/{ref}-render{i}.png' for i in (1, 2, 3)]})
    scores = info[ref]['scores']; mean = round(sum(scores.values())/len(scores), 2)
    lines = [f"# {ref} {nrhp['name']} — REVIEW (Flathead churn 2026-12-28)", "",
      f"Match: {meta['match']['status']} GERS {meta['match']['gers']} assumptive={meta['match']['assumptive']} tier {meta['match']['tier']} distanceM {meta['match']['distanceM']} areaM2 {meta['match']['areaM2']}",
      "Evidence: " + "; ".join(meta['match']['evidence']), "",
      f"Nomination: {nrhp['nominationTextUrl']} | {nrhp['nominationPhotosUrl']} (cache conflation/flathead-churn/cache/{ref}-*.pdf, text read, photos viewed)", "",
      "## Iterations"] + [f"- {x}" for x in info[ref]['iter']] + ["",
      "## Critical judge (same-agent second pass, depth limit — NOT independent review)",
      f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish; Schoenberger held at 2.",
      "", "## Gaps"] + [f"- {x}" for x in info[ref]['gaps']] + ["",
      f"Result: {e['status']} {e['modelPath']} bytes={e['bytes']} sha256={e['sha256']}" +
      (f" — HELD: {e['heldReason']}" if held else "")]
    (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines) + "\n")
    print(ref, e['status'], len(data), sha[:12])
models = idx['models']
idx['counts'] = {'entries': len(models),
  'finished': sum(e['status'] == 'finished' for e in models.values()),
  'held': sum(e['status'] == 'held' for e in models.values()),
  'queued': sum(e['status'] == 'queued' for e in models.values()),
  'publishableRefs': sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
with open(idx_path, 'w') as f:
    yaml.safe_dump(idx, f, sort_keys=False, allow_unicode=True, width=120)
print(idx['counts'])
# validate: refs unique, GERS unique, finished paths exist, held absent from web
refs = [r for e in models.values() for r in e['nrhpRefs']]
assert len(refs) == len(set(refs)), 'dup refs'
for e in models.values():
    if e['status'] == 'finished':
        assert (ROOT/e['modelPath']).exists(), e['modelPath']
    if e['held']:
        assert not e.get('web') and not e['publishable']
print('validate ok', len(refs), 'refs')
