---
nrhp_ref: '100005148'
nrhp_refs_all:
- '100005148'
name: Heritage Museum, The
state: montana
county: Lincoln
county_slug: lincoln
city: Libby
address: 34067 US 2
gers_id: a6834987-98e1-4b86-a312-c828b4a483ce
status: finished
publishable: true
held_reason: null
lon: -115.5432601
lat: 48.3721598
eave_height_m: 5.43
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005148
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100005148.py
model_file: models/montana/lincoln/models-by-gers/a6834987-98e1-4b86-a312-c828b4a483ce.gltf
index: models/montana/lincoln/index.yaml
---

# 100005148 — Heritage Museum, The

34067 US 2, Libby, Lincoln County, Montana.

Status **finished**. GERS `a6834987-98e1-4b86-a312-c828b4a483ce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005148.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- twelve-sided building features a 130-foot-diameter first floor and a 30-foot-diameter cupola
- hand-peeled and notched the logs
- View looking east at the Heritage Museum facade (nomination photo caption)
- unique 12-sided log building and a 3-story matching cupola

## Gaps

- NPS Text and Photos PDFs not digitized (1965-byte PNG placeholder); sculpted from Historic Montana sign text + nomination/front photos, labeled
- Heights by photo proportion/person scale; Overture ML 5.43m rejected as roof-surface average for a 3-story cupola building
- Exact entrance face within west vertex inferred from 'looking east at facade' caption; sparse window placement inferred (walls mostly blank in photos)
- Other site buildings (cookhouse, pavilion, Swamp Creek hall) not modeled - matched building only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
