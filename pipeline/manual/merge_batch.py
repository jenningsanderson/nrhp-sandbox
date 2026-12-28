#!/usr/bin/env python3
"""Coordinator merge for manual NRHP batches. Usage: merge_batch.py REF [REF...]
Serial only. Updates manifest, by-GERS packet (model+metadata), manual-progress.
Children must NOT run this; coordinator merges one completed batch at a time."""
import json, os, shutil, sys, copy

ROOT = os.path.expanduser('~/workspace/helena-procedural-buildings')
os.chdir(ROOT)
refs = sys.argv[1:]
assert refs, 'no refs'

mpath = 'public/models/montana/manifest.json'
ppath = 'public/data/nrhp-enrich/manual-progress.json'
manifest = json.load(open(mpath))
progress = json.load(open(ppath))
by_ref = {e['nrhpRef']: e for e in manifest['models']}

for ref in refs:
    assert ref not in progress['manualDone'], f'{ref} already merged'
    result = json.load(open(f'public/data/nrhp-enrich/manual-review/{ref}-result.json'))
    assert result['ref'] == ref and result.get('manual'), ref
    assert result.get('iterations', 0) >= 2, f'{ref} iterations<2'
    model_path = f'public/models/montana/{ref}.gltf'
    actual = os.path.getsize(model_path)
    assert actual == result['bytes'], f'{ref} bytes {actual} != result {result["bytes"]}'
    for p in [f'pipeline/manual/{ref}.py',
              f'public/data/nrhp-enrich/manual-review/{ref}-REVIEW.md']:
        assert os.path.exists(p), p
    e = by_ref[ref]
    e['bytes'] = result['bytes']
    e['triangles'] = result['triangles']
    e['totalHeightM'] = result['totalHeightM']
    e['applied'] = {'manual': True, 'method': 'manual-bespoke-sculpted',
                    'script': f'pipeline/manual/{ref}.py',
                    'review': f'public/data/nrhp-enrich/manual-review/{ref}-REVIEW.md'}
    e.setdefault('provenance', {})['materials'] = result
    # by-GERS packet
    packet = f"public/models/by-gers/{e['buildingId']}"
    assert os.path.isdir(packet), packet
    shutil.copyfile(model_path, f'{packet}/model.gltf')
    md = json.load(open(f'{packet}/metadata.json'))
    model_copy = {k: copy.deepcopy(v) for k, v in e.items() if k != 'synthesis'}
    md['model'] = model_copy
    md['provenance'] = copy.deepcopy(e['provenance'])
    md['applied'] = copy.deepcopy(e['applied'])
    with open(f'{packet}/metadata.json', 'w') as f:
        json.dump(md, f, indent=1)
        f.write('\n')
    progress['manualDone'].append(ref)
    print(ref, e['name'], result['bytes'], result['triangles'],
          'totalH', result['totalHeightM'], 'iters', result['iterations'],
          'mismatch', result.get('footprintMismatch'))

progress.setdefault('batches', []).append(refs)
with open(mpath, 'w') as f:
    json.dump(manifest, f, indent=1)
    f.write('\n')
with open(ppath, 'w') as f:
    json.dump(progress, f, indent=1)
    f.write('\n')
print('manualDone', len(progress['manualDone']), '/', progress['total'])
