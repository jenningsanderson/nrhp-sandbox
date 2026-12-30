---
nrhp_ref: '79001415'
nrhp_refs_all:
- '79001415'
name: Krohne Island House
state: montana
county: Park
county_slug: park
city: Livingston
address: Krohne Island
gers_id: 137096e0-c8a8-4493-913c-e715e3b14842
status: finished
publishable: true
held_reason: null
lon: -110.54243772099994
lat: 45.67067633200003
eave_height_m: 3.55
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001415
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001415.py
model_file: models/montana/park/models-by-gers/137096e0-c8a8-4493-913c-e715e3b14842.gltf
index: models/montana/park/index.yaml
---

# 79001415 — Krohne Island House

Krohne Island, Livingston, Park County, Montana.

Status **finished**. GERS `137096e0-c8a8-4493-913c-e715e3b14842`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001415.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Front orientation inferred from photo looking east
- Screened porch/bay simplified; flat-deck balustrade rails only
- Ashlar coursing as bands, no stone texture

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79001415 Krohne Island House — REVIEW (Missoula+singles churn B 2026-12-28)**

County: Park (park)  Match: matched GERS 137096e0-c8a8-4493-913c-e715e3b14842 assumptive=True tier B distanceM 21.96
Evidence: Nearest 137096e0 (22.0m, 113.3m2, 14.4x7.8m rotated rectangle, ML h4.38) accepted assumptive: contains 1500 East Callender Street + Krohne John D place inside; end of E Callender = Krohne Island per photo caption; a0e77dd7 (141m2, 1492 E Callender) / 3c56c3ae (1490) rejected: neighbouring houses west

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001415.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001415.pdf (cache conflation/missoula-singles-churn/cache/79001415-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 bespoke sculpt from Section 7 + photos, rooted in Overture 2026-12-16.0 footprint
- render2 largest render-vs-photo discrepancy fixed (roof/orientation/porch/viewpoint per script comments)
- render3 same-agent critical judge pass fix applied; scores below

### Critical judge (same-agent second pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3.5} mean 3.4. Footprint-fit <2.5 => held demote.

### Gaps
- Front orientation inferred from photo looking east
- Screened porch/bay simplified; flat-deck balustrade rails only
- Ashlar coursing as bands, no stone texture

Result: finished models/montana/park/models-by-gers/137096e0-c8a8-4493-913c-e715e3b14842.gltf bytes=50884 sha256=97093ab378a721f22036e178765ba85f537596cf56242041bb6754b4ca93195d
