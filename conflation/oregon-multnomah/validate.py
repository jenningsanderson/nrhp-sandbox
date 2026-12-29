#!/usr/bin/env python3
import yaml, hashlib, os, json, collections
from pathlib import Path
from yaml import CSafeLoader
ROOT=Path(__file__).resolve().parents[2]
idx=yaml.load(open(ROOT/'models/oregon/multnomah/index.yaml'),Loader=CSafeLoader)
models=idx['models']; errs=[]
refs=[]
for k,e in models.items():
    refs+=e.get('nrhpRefs') or []
    if e.get('gersId')!=k: errs.append(f'key!=gersId {k}')
    p=ROOT/e['modelPath']
    if not p.exists(): errs.append(f'missing model {k}'); continue
    data=p.read_bytes()
    if len(data)!=e['bytes']: errs.append(f'bytes mismatch {k}')
    if hashlib.sha256(data).hexdigest()!=e['sha256']: errs.append(f'sha mismatch {k}')
    try: json.loads(data)
    except Exception as ex: errs.append(f'gltf parse {k} {ex}')
    if e['status']=='held' and e.get('web'): errs.append(f'held with web {k}')
    if e['status']=='finished' and not e.get('web'): errs.append(f'finished no web {k}')
    if e['status']=='finished' and e.get('held'): errs.append(f'finished held flag {k}')
dup=[r for r,c in collections.Counter(refs).items() if c>1]
# duplicate refs may be pre-existing shared listings; report only
files={f[:-5] for f in os.listdir(ROOT/'models/oregon/multnomah/models-by-gers') if f.endswith('.gltf')}
print('counts in file',idx['counts'])
print('computed entries',len(models),'finished',sum(e['status']=='finished' for e in models.values()),
 'held',sum(e['status']=='held' for e in models.values()),'queued',sum(e['status']=='queued' for e in models.values()),
 'web refs',sum(len(e.get('web') or []) for e in models.values()))
print('files',len(files),'orphan',sorted(files-set(models)),'missing',sorted(set(models)-files))
print('duplicate refs (pre-existing shared?)',dup)
print('errors',errs[:20],'n=',len(errs))
assert not errs and not (files-set(models)) and not (set(models)-files)
print('VALIDATE OK')
