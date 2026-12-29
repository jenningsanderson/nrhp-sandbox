---
nrhp_ref: '87001198'
nrhp_refs_all:
- '87001198'
name: Keith, Harry C., House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 538 Fifth Ave. E
gers_id: 3861d0d2-424e-4fd9-bf94-25afde219ac6
status: finished
publishable: true
held_reason: null
lon: -114.3048239
lat: 48.1943915
eave_height_m: 6.65
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001198.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001198.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001198
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint (19.9x16.6m) includes east porch and NE porte-cochere; main block modeled
    u[-10.4,6.8] v[-6.7,4.6] within it, split interpreted from text+photos, not surveyed.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001198.py
model_file: models/montana/flathead/models-by-gers/3861d0d2-424e-4fd9-bf94-25afde219ac6.gltf
index: models/montana/flathead/index.yaml
---

# 87001198 — Keith, Harry C., House

538 Fifth Ave. E, Kalispell, Flathead County, Montana.

Status **finished**. GERS `3861d0d2-424e-4fd9-bf94-25afde219ac6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001198.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-and-one-half story house is of frame construction with brick veneer on the first two stories and coursed shingle work on the gambrel roof ends
- roof is a cross gambrel with wide, returning eaves
- dentilated frieze that encircles the building at the eave line
- rounded corner bay at the southeast corner and projecting, half-hexagonal, two-story bays on both the north and south elevations
- oriel window with syma-curve base and roof protrudes from the east gambrel end
- Doric columns support the large porch with balcony above that stretches across the entire of the east (front) facade, wraps around the northeast corner, and extends to form a porte-cochere on the north elevation

## Footprint mismatch

Footprint (19.9x16.6m) includes east porch and NE porte-cochere; main block modeled u[-10.4,6.8] v[-6.7,4.6] within it, split interpreted from text+photos, not surveyed.

## Gaps

- Main-block vs porch/porte-cochere split inside footprint is interpretation; NW notch treated as real
- Cross-gambrel valley geometry approximated by intersecting gambrel prisms
- West/rear fenestration inferred; p.5 photo is interior
- Porte-cochere ground level shown with balustrade like balcony (photo partly obscured)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
