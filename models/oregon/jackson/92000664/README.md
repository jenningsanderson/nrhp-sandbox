---
nrhp_ref: '92000664'
nrhp_refs_all:
- '92000664'
name: Sweeney, Dr. Charles T. and Mary, House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 2336 Table Rock Rd.
gers_id: f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3
status: finished
publishable: true
held_reason: null
lon: -122.88464118571427
lat: 42.352115271428566
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000664.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000664.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000664
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.8/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.88464118571427
  lat: 42.352115271428566
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000007000000383a9d1a9eb85ec0fcfecd8b132d454031a53f459fb85ec0f6419605132d4540614381889eb85ec06f0ed76a0f2d4540e56f8cae9cb85ec08764123f102d4540e510cc2c9db85ec002f04fa9122d454068791edc9db85ec05c97755a122d4540383a9d1a9eb85ec0fcfecd8b132d4540
  bbox:
  - -122.8847211
  - 42.352033
  - -122.8845631
  - 42.352159
  index_anchor_offset_m: 2.32
---

# 92000664 — Sweeney, Dr. Charles T. and Mary, House

2336 Table Rock Rd., Medford, Jackson County, Oregon.

Status **finished**. GERS `f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Alcove merged in polygon
- Bullseye dormers simplified

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.8/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3 (all modelled GERS ['f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3']) assumptive, old GERS 81e3ad6e-228f-422c-a8dc-99b039a61a4f
Rejection/reassignment/lobe evidence:
- REASSIGNED f9e80d1f 109m2 9.7x12.8m at 2336 Table Rock vs 9.8x11.0m+alcove
- Nearest 0da2e3d1 contains 2386 rejected; 2402 candidates rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000664.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000664.pdf (cache conflation/oregon-jackson-marion/cache/92000664-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 2st French Renaissance high hip clipped gables bullseye dormers brick/stucco 32x36ft+alcove

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=4 openingsBays=4 features=3.5 materials=3.5 footprintFit=4 mean=3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- Alcove merged in polygon
- Bullseye dormers simplified

Result: finished models/oregon/jackson/models-by-gers/f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3.gltf bytes=53820 sha256=7c9334f01fdf4cd1a8026cccdb53f42707c00db24029376e6cfab2857def82b1
