---
nrhp_ref: '94000140'
nrhp_refs_all:
- '94000140'
name: Wellman Block
state: montana
county: Meagher
county_slug: meagher
city: White Sulphur Springs
address: 206 E. Main St.
gers_id: 30538335-d35f-4914-a73b-45f4a9df0277
status: finished
publishable: true
held_reason: null
lon: -110.900729
lat: 46.54796924
eave_height_m: 7.0
total_height_m: 9.48
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000140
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
source_script: pipeline/manual/94000140.py
model_file: models/montana/meagher/models-by-gers/30538335-d35f-4914-a73b-45f4a9df0277.gltf
index: models/montana/meagher/index.yaml
anchor:
  lon: -110.900729
  lat: 46.54796924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000765666a5a4b95bc045f7072527464740bdcee1b5a6b95bc0636cd73a27464740b7f704e4a6b95bc0915154ec1e464740707f89d3a4b95bc073dc84d61e464740765666a5a4b95bc045f7072527464740
  bbox:
  - -110.9008112
  - 46.5478161
  - -110.9006742
  - 46.5480722
  index_anchor_offset_m: 96.51
---

# 94000140 — Wellman Block

206 E. Main St., White Sulphur Springs, Meagher County, Montana.

Status **finished**. GERS `30538335-d35f-4914-a73b-45f4a9df0277`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000140.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Pediment lettering WELLMAN BLOCK 1911 not fabricated as texture; geometry only
- Amethyst transom glass desaturated by judge
- Rear stair simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94000140 Wellman Block — REVIEW (Missoula+singles churn B 2026-12-28)**

County: Meagher (meagher)  Match: matched GERS 30538335-d35f-4914-a73b-45f4a9df0277 assumptive=True tier B distanceM 85.6
Evidence: 45795924 (310.4m2, named 2 Bassett Brewery) rejected: brewery was at 202 E Main (web search 2026-12-28), west neighbour; Reassigned 30538335 (272.3m2, 28.0x9.7m long rectangle perpendicular to Main, OSM): east of brewery in 202/206/210 sequence (Strand Theater 210 east), 206 E Main address point 6.5m north of front, Red Ants Pants place at 206 E Main 8.2m - Red Ants opened in historic Wellman Block per 2019 WSS survey; 78e76e5b merged Mathis Food Farm block west rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000140.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000140.pdf (cache conflation/missoula-singles-churn/cache/94000140-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 bespoke sculpt from Section 7 + photos, rooted in Overture 2026-12-16.0 footprint
- render2 largest render-vs-photo discrepancy fixed (roof/orientation/porch/viewpoint per script comments)
- render3 same-agent critical judge pass fix applied; scores below

### Critical judge (same-agent second pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 4, 'materials': 3.5, 'footprintFit': 3.5} mean 3.8. Footprint-fit <2.5 => held demote.

### Gaps
- Pediment lettering WELLMAN BLOCK 1911 not fabricated as texture; geometry only
- Amethyst transom glass desaturated by judge
- Rear stair simplified

Result: finished models/montana/meagher/models-by-gers/30538335-d35f-4914-a73b-45f4a9df0277.gltf bytes=94045 sha256=027fa6356d94f29efa77dcd23a6361399623deec32feb254f38b5b1ada5f350e
