import re, glob, collections, json
entries=[]
for f in sorted(glob.glob('models/oregon/*/index.yaml')):
    county=f.split('/')[-2]
    cur=None; in_models=False; last_field=None
    for line in open(f):
        if line.startswith('models:'): in_models=True; continue
        if not in_models: continue
        m=re.match(r'^  (\S+):\s*$',line)
        if m:
            cur={'county':county,'key':m.group(1),'nrhpRefs':[],'heldRefs':[]}; entries.append(cur); last_field=None; continue
        if cur is None: continue
        m=re.match(r'^    (\w+):\s*(.*)$',line)
        if m:
            last_field=m.group(1)
            if last_field not in ('nrhpRefs','heldRefs'): cur[last_field]=m.group(2).strip()
            continue
        m=re.match(r'^    - (.+)$',line)
        if m and last_field in ('nrhpRefs','heldRefs'):
            cur[last_field].append(m.group(1).strip().strip("'")); continue
        # wrapped plain scalar continuation for heldReason (6-space indent, not nested key)
        if last_field=='heldReason' and re.match(r'^      \S',line) and not re.match(r'^      \w+:',line):
            cur['heldReason']=(cur.get('heldReason','')+' '+line.strip()).strip()
print('entries',len(entries),collections.Counter(e.get('status') for e in entries))
held=[e for e in entries if e.get('status')=='held']
print('held',len(held),'with modelFile',sum(1 for e in held if e.get('modelFile') not in (None,'null')))
print('held unmatched-key',sum(1 for e in held if e['key'].startswith('unmatched-')))
print('finished w heldRefs',[(e['county'],e['heldRefs']) for e in entries if e.get('status')=='finished' and e.get('heldRefs')])
for e in held[:15]: print(e['county'],e['key'][:20],e['nrhpRefs'],repr(e.get('heldReason'))[:220])
json.dump(held,open('/tmp/or_held.json','w'),indent=1)

import collections as C
def cat(r):
    s=(r or '').lower()
    if any(k in s for k in ['demolish','no longer extant','destroyed','gone','not extant','removed']): return 'demolished/gone'
    if any(k in s for k in ['duplicate','shared','claimed','already matched','two refs','same gers']): return 'duplicate/shared claim'
    if any(k in s for k in ['no footprint','missing footprint','no candidate','unmatched','no building','absent']): return 'missing/no footprint'
    if any(k in s for k in ['thin','sliver','fragment','split polygon','longitudinal']): return 'thin/fragment/split'
    if any(k in s for k in ['orientation','rotated','wrong axis','long axis']): return 'orientation wrong'
    if any(k in s for k in ['merge','oversize','too large','covers ','ensemble','complex','fills ','rectangle fills','extra mass','adjacent mass','second ','annex']): return 'merged/oversize footprint'
    if any(k in s for k in ['wrong footprint','wrong building','misidentif','not the ','contradict']): return 'wrong/contradicted footprint'
    if any(k in s for k in ['district','contributing','multiple buildings','several buildings','farm with']): return 'complex/district multi-building'
    if any(k in s for k in ['address','name mismatch','renumber']): return 'address/name mismatch'
    if any(k in s for k in ['rematch','split','redraw']): return 'rematch/split (unspecified)'
    return 'other'
for e in held: e['cat']=cat(e.get('heldReason'))
print('CATS',C.Counter(e['cat'] for e in held))
print('COUNTY held',C.Counter(e['county'] for e in held).most_common())
for c in C.Counter(e['cat'] for e in held):
    ex=[e for e in held if e['cat']==c][:3]
    print('\n##',c)
    for e in ex: print(' ',e['county'],e['nrhpRefs'],repr(e.get('heldReason'))[:200])
# rematch explicit + ratio mentions
print('explicit rematch/split/redraw words',sum(1 for e in held if any(k in (e.get('heldReason') or '').lower() for k in ['rematch','split','redraw'])))
print('modelled lobe/portion only',sum(1 for e in held if any(k in (e.get('heldReason') or '').lower() for k in ['lobe only','portion only','modelled on','modeled on'])))
json.dump(held,open('/tmp/or_held.json','w'),indent=1)
