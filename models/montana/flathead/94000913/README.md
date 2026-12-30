---
nrhp_ref: '94000913'
nrhp_refs_all:
- '94000913'
name: Scott--Forhan House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 326 Fourth Ave. W.
gers_id: 09b8a9a6-b50a-4a6d-a00f-064710c55b28
status: finished
publishable: true
held_reason: null
lon: -114.31874459999999
lat: 48.194145400000004
eave_height_m: 4.83
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000913.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000913.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000913
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Overture polygon 17.5x8.1m rectangle simplifies main block (14.3x8.1m) + projecting
    entry east + rear deck west; model insets main block accordingly. Contributing garage at rear lot
    is separate and not in model.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000913.py
model_file: models/montana/flathead/models-by-gers/09b8a9a6-b50a-4a6d-a00f-064710c55b28.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31874459999999
  lat: 48.194145400000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000f62686e464945cc007b47405db18484047ffcbb568945cc07e18213cda184840c520b07268945cc0e54526e0d71848408b8a389d64945cc09d6516a1d8184840f62686e464945cc007b47405db184840
  bbox:
  - -114.318891
  - 48.194088
  - -114.318641
  - 48.194184
  index_anchor_offset_m: 1.93
---

# 94000913 — Scott--Forhan House

326 Fourth Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `09b8a9a6-b50a-4a6d-a00f-064710c55b28`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000913.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- first floor was also given a brick veneer when the second floor was added
- house originally had a full-width front porch extending around the projecting entry; the porch is gone, but the entry remains
- metal roof, clapboard siding on the second floor, and brick veneer on the first
- small hipped dormer on the front elevation
- windows are one-over-one-light wooden double-hung units
- house has two brick chimneys

## Footprint mismatch

Overture polygon 17.5x8.1m rectangle simplifies main block (14.3x8.1m) + projecting entry east + rear deck west; model insets main block accordingly. Contributing garage at rear lot is separate and not in model.

## Gaps

- Main-block depth 14.3m inferred to fill footprint envelope with entry+deck; no NRHP dimension
- Contributing rear garage (photo p.7) not modeled - matched building only
- Upper clapboard is cream material + shadow lines, no clapboard texture (single wall texture is brick)
- Side/rear window counts from photos, partly tree-obscured

## Judge / review summary

_No judge/review summary recorded in index.yaml._
