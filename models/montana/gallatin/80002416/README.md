---
nrhp_ref: '80002416'
nrhp_refs_all:
- '80002416'
name: Barnett, R. T., and Company Building
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 13 E. Main St.
gers_id: 5f93691a-b6e9-44c1-8f86-0599b0bdd439
status: finished
publishable: true
held_reason: null
lon: -111.03759413333334
lat: 45.67839845
eave_height_m: 5.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002416
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon 30.5x11.6m is a merged/truncated row segment vs nominated
    30x125 ft (9.14x38.1m). Model is evidence form anchored on south Main St frontage at east end of polygon,
    extending 38.1m north beyond truncated footprint; west ~21m of polygon (adjoining building) left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002416.py
model_file: models/montana/gallatin/models-by-gers/5f93691a-b6e9-44c1-8f86-0599b0bdd439.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03759413333334
  lat: 45.67839845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000006000000ca92944f6ac25bc0406f850bd4d64640af0793e263c25bc06aee320dd4d646407a67fee263c25bc08cb8a57ad7d6464024e131f268c25bc06239f878d7d646405e526b506ac25bc0cd792178d7d64640ca92944f6ac25bc0406f850bd4d64640
  bbox:
  - -111.0377389
  - 45.6783461
  - -111.0373465
  - 45.6784509
  index_anchor_offset_m: 4.0
---

# 80002416 — Barnett, R. T., and Company Building

13 E. Main St., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `5f93691a-b6e9-44c1-8f86-0599b0bdd439`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002416.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story (and full basement) brick and decorative stone commercial structure
- measures 32 feet in height, 30 feet wide, and 125 feet deep
- north side of Main Street
- Victorian-gothic entrance at street level to the paired onion domes above the cornice line
- white limestone provided a base for pink brick pilasters
- second floor exterior features four evident window bays

## Footprint mismatch

MAJOR: Overture polygon 30.5x11.6m is a merged/truncated row segment vs nominated 30x125 ft (9.14x38.1m). Model is evidence form anchored on south Main St frontage at east end of polygon, extending 38.1m north beyond truncated footprint; west ~21m of polygon (adjoining building) left empty.

## Gaps

- Onion domes/oriel modelled in original/restored form (removed after 1929 earthquake; 1980 restoration reconstructing them per nomination).
- Dome total height by photo proportion; cornice 32 ft is text height.
- Stained-glass lunettes, carved capitals and weathervane detail simplified.
- Exact position within merged footprint inferred as east end (adjoining structure was west; west party wall removed 1962).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
