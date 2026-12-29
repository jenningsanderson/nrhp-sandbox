---
nrhp_ref: '94000876'
nrhp_refs_all:
- '94000876'
name: City Water Department
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 336 First Ave. E.
gers_id: 7f756414-070e-49a8-8348-7e31ae20dcdc
status: finished
publishable: true
held_reason: null
lon: -114.3114533
lat: 48.1954609
eave_height_m: 5.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000876.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000876.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000876
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM polygon is a merged 46x73m complex incl. adjoining City Hall/public-works
    buildings. Model is only the Water Department, 13.31x25.9m, front on the ENE-facing footprint segment
    (16.05,-4.64)-(12.62,8.21) extending WSW; rest of polygon left empty.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000876.py
model_file: models/montana/flathead/models-by-gers/7f756414-070e-49a8-8348-7e31ae20dcdc.gltf
index: models/montana/flathead/index.yaml
---

# 94000876 — City Water Department

336 First Ave. E., Kalispell, Flathead County, Montana.

Status **finished**. GERS `7f756414-070e-49a8-8348-7e31ae20dcdc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000876.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story brick City Water Department building
- designed in the Georgian Revival style by Kalispell architect Fred Brinkman
- round-arched windows with fanlights and sidelights, the arched balustrade over the projecting entry, the pilasters with Corinthian capitals flanking the doorway, the bracketed cornice, and the ribbon of arched windows on the north
- concrete cornice has brackets and is surmounted by a concrete name plate
- basement below the first-floor windows is also white concrete, contrasting with the red brick
- front of the building is constructed of finish brick; the rear wing is constructed of local pink/orange brick

## Footprint mismatch

MAJOR: Overture/OSM polygon is a merged 46x73m complex incl. adjoining City Hall/public-works buildings. Model is only the Water Department, 13.31x25.9m, front on the ENE-facing footprint segment (16.05,-4.64)-(12.62,8.21) extending WSW; rest of polygon left empty.

## Gaps

- Name plate modeled blank (no lettering)
- Rear wing pink/orange brick vs front finish brick not color-split (single wall material in glTF palette)
- Front width from footprint segment; text width OCR-garbled, depth 85ft used
- South elevation fenestration largely inferred (alley photo p.11 only)
- Heights by photo proportion; Overture ML 5.30m is complex-wide mean

## Judge / review summary

_No judge/review summary recorded in index.yaml._
