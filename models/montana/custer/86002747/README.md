---
nrhp_ref: '86002747'
nrhp_refs_all:
- '86002747'
name: Harmon, William, House
state: montana
county: Custer
county_slug: custer
city: Miles City
address: 1005 Palmer
gers_id: 24106a59-efa8-4091-8935-49df67520916
status: finished
publishable: true
held_reason: null
lon: -105.8468136
lat: 46.4099922
eave_height_m: 7.33
total_height_m: 12.67
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002747.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002747.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002747
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002747.py
model_file: models/montana/custer/models-by-gers/24106a59-efa8-4091-8935-49df67520916.gltf
index: models/montana/custer/index.yaml
---

# 86002747 — Harmon, William, House

1005 Palmer, Miles City, Custer County, Montana.

Status **finished**. GERS `24106a59-efa8-4091-8935-49df67520916`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002747.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Veranda assumed inside ML footprint outline; main block inset 2.2m behind veranda columns on front/sides.
- Elliptical-turned-angular west bay approximated by box bay + cone roof.
- Scalloped shingles are flat trim material; segmental arch heads approximated by header strips.
- Barn/garage (Photos p.3/11) excluded - separate resource, not in footprint. Ridge 10.55m vs manifest total 10.06m.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
