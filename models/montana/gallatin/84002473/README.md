---
nrhp_ref: '84002473'
nrhp_refs_all:
- '84002473'
name: Spieth and Krug Brewery
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 238-246 E. Main St.
gers_id: f20e4adb-f1cf-4ec8-b7cc-0bbdcd29248a
status: finished
publishable: true
held_reason: null
lon: -111.03306124000001
lat: 45.67911416
eave_height_m: 5.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002473.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002473.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002473
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: GERS footprint is 7.5m wide x 22.2m deep, about half the evidence facade
    width - the 8 arched upper openings in photo p.1 cannot fit 7.5m. Model is evidence form 15.6m wide
    x 22m deep centred on the footprint centroid with front at its north edge, overhanging the polygon
    E/W (plus west stairwell annex). Join/footprint needs coordinator review.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/84002473.py
model_file: models/montana/gallatin/models-by-gers/f20e4adb-f1cf-4ec8-b7cc-0bbdcd29248a.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03306124000001
  lat: 45.67911416
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000681a5e5a1ec25bc00856d5cbefd6464062e75c401ec25bc0fad4b14ae9d6464068f283a91cc25bc00c129150e9d6464045a6d7c11cc25bc03e0d73ddefd64640681a5e5a1ec25bc00856d5cbefd64640
  bbox:
  - -111.0331026
  - 45.6789945
  - -111.0329994
  - 45.6791951
  index_anchor_offset_m: 2.36
---

# 84002473 — Spieth and Krug Brewery

238-246 E. Main St., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `f20e4adb-f1cf-4ec8-b7cc-0bbdcd29248a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002473.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- red brick was used for the first floor and yellow brick for the second
- lofty, two story brick structure
- decorative metal cornice that runs the full length of the building
- balcony between the two doorways and the distinctive arched windows of the second floor
- Cast iron columns marked "Bozeman Foundry"
- windows are wood double-hung 1/1 units set in brick arches of soldier bricks

## Footprint mismatch

MAJOR: GERS footprint is 7.5m wide x 22.2m deep, about half the evidence facade width - the 8 arched upper openings in photo p.1 cannot fit 7.5m. Model is evidence form 15.6m wide x 22m deep centred on the footprint centroid with front at its north edge, overhanging the polygon E/W (plus west stairwell annex). Join/footprint needs coordinator review.

## Gaps

- Footprint half-width mismatch (see footprintMismatch) - model overhangs GERS polygon
- Eave 8.6/cornice 9.4 by photo proportion; area-default 5.0/5.0 rejected
- Rear addition window pattern simplified (text: most openings changed)
- West annex dimensions from photo p.1 only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
