---
nrhp_ref: '78001684'
nrhp_refs_all:
- '78001684'
name: St. Joseph's Hospital
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: U.S. 87
gers_id: 34cdf339-eb0a-41ee-8c75-d4facae5335c
status: finished
publishable: true
held_reason: null
lon: -109.4193333
lat: 47.0685598
eave_height_m: 7.68
total_height_m: 14.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001684
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Polygon is whole merged hospital complex (~82m NW-SE incl. additions and nursing-school
    block), not a single-period building; decomposition follows polygon steps. Separate boiler house/laundry
    buildings not in polygon, not modeled. Overture ML height 7.68m rejected vs 2.5-3 tall stories + parapet
    in photos.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001684.py
model_file: models/montana/fergus/models-by-gers/34cdf339-eb0a-41ee-8c75-d4facae5335c.gltf
index: models/montana/fergus/index.yaml
---

# 78001684 — St. Joseph's Hospital

U.S. 87, Lewistown, Fergus County, Montana.

Status **finished**. GERS `34cdf339-eb0a-41ee-8c75-d4facae5335c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001684.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two and a half stories above grade and a lower floor half below grade
- crowned by a stone balustrade around a second floor roof deck
- stone parapet wall having blind arcading of rectangular spaces
- distinctive stone cross of the botonee type
- windows of the chapel on the southwest facade are two stories in height
- false-fronted gable that breaks the continuous stone parapet

## Footprint mismatch

Polygon is whole merged hospital complex (~82m NW-SE incl. additions and nursing-school block), not a single-period building; decomposition follows polygon steps. Separate boiler house/laundry buildings not in polygon, not modeled. Overture ML height 7.68m rejected vs 2.5-3 tall stories + parapet in photos.

## Gaps

- Bay counts on long facades estimated from photos pp.7,9 (no full elevation photo)
- Nursing school brick walls share stone wall material (single wall texture); distinguished by quoins/pediment/niche/concrete base
- Statue figures abstract (cylinder/sphere), plaque/sign blank no lettering
- Interior photos pp.1,11,13 not modeled
- Boiler/laundry separate buildings not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
