---
nrhp_ref: '91000750'
nrhp_refs_all:
- '91000750'
name: Lockridge House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 301 Mission St.
gers_id: c68d1f25-40e2-423a-8786-65323309c82f
status: finished
publishable: true
held_reason: null
lon: -114.0963772
lat: 46.5101015
eave_height_m: 5.15
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000750.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000750.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000750
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR identity/footprint flag: match is low-confidence/provisional and the OSM
    polygon is an irregular L (17.5x15.6m; east leg 6.0x10.9m, west leg 11.1x15.0m) that does not cleanly
    decompose into the square main block + narrower rear wing described in Section 7. Evidence form fitted
    into polygon (main+porch east leg, wing+sun porch west leg); if the join is wrong this is not a verified
    portrait o…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000750.py
model_file: models/montana/ravalli/models-by-gers/c68d1f25-40e2-423a-8786-65323309c82f.gltf
index: models/montana/ravalli/index.yaml
---

# 91000750 — Lockridge House

301 Mission St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `c68d1f25-40e2-423a-8786-65323309c82f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000750.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story house designed in a variation of the vernacular pyramidal cottage form
- rectangular block capped by a steep pyramidal roof, with a projecting wing with a gabled roof at the rear
- constructed entirely of ashlar-faced, cast concrete blocks
- truncated pyramid with a central chimney
- open, projecting porch, with a low hipped roof supported by square wooden posts
- Symmetrical, 20-light rectangular windows flank the doorway

## Footprint mismatch

MAJOR identity/footprint flag: match is low-confidence/provisional and the OSM polygon is an irregular L (17.5x15.6m; east leg 6.0x10.9m, west leg 11.1x15.0m) that does not cleanly decompose into the square main block + narrower rear wing described in Section 7. Evidence form fitted into polygon (main+porch east leg, wing+sun porch west leg); if the join is wrong this is not a verified portrait of the house.

## Gaps

- TEXT-ONLY: Photos PDF is NPS not-digitized placeholder and Text PDF contains no photographs; sculpted from Section 7 alone
- Heights estimated from described form (eave 3.5m, pyramid top 7.3m, chimney 8.3m); Overture ML eave 5.15m/total 9.4m not adopted
- Garage and log guest house (separate outbuildings) not modeled; modern rear deck and stone planters not modeled
- 20-light windows suggested by mullion geometry, not full lite count; leaded borders not modeled
- No photo-vs-render comparison possible

## Judge / review summary

_No judge/review summary recorded in index.yaml._
