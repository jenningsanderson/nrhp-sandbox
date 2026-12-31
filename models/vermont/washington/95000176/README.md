---
nrhp_ref: '95000176'
name: Leonard, Chauncey B. House
state: vermont
county: Washington
city: Berlin
address: N side Shed Rd., about 0.2 mi W of Scott Hill Rd.
gers_id: 65335a27-cc48-4d23-bcc4-001f40650b11
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White clapboard,
  post-supported Queen Anne porches, diagonal-gable/shinglework panels and regularised 5x3 front fix the
  stage-3 tan/thin-slab discrepancy with no massing regression; still held because twin chimneys render
  pale vs brick, shinglework barely reads, windows are X-slashes, and footprint merges house/wing/barn/garage.
lon: -72.57934455833333
lat: 44.21095300833333
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000176
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White clapboard,
    post-supported Queen Anne porches, diagonal-gable/shinglework panels and regularised 5x3 front fix
    the stage-3 tan/thin-slab discrepancy with no massing regression; still held because twin chimneys
    render pale vs brick, shinglework barely reads, windows are X-slashes, and footprint merges house/wing/barn/garage.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: footprint merges house/wing/barn/garage; modelled as main block + appendage block
sculpt: sculpt.py
anchor:
  lon: -72.57934455833333
  lat: 44.21095300833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004397265b132552c0f0164850fc1a464073637ac2122552c0d1c31a78ff1a4640e4a5f67d132552c0d01f3fc0ff1a4640e5637781122552c0b68311fb041b4640192ce631142552c0fd2fd7a2051b46406ccb80b3142552c0d546d0f3021b46409c69c2f6132552c0402bd5aa021b46405b327d65142552c0b290ca5e001b46402b3817da142552c04750a15f001b4640efeeb72c152552c0606a95aafe1a46405bbf4f0b142552c078222d3afe1a46404ffa8c55142552c0cc26c0b0fc1a46404397265b132552c0f0164850fc1a4640
  bbox:
  - -72.5794174
  - 44.210825
  - -72.5792545
  - 44.2111095
publishable: false
---

# 95000176 — Leonard, Chauncey B. House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.6, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Chauncey B. Leonard House c.1845/c.1900: 1.5-story gable-roof 5x3-bay Classic Cottage c.40.5x26.5ft, Greek Revival with Queen Anne additions: diagonal clapboards in gable peaks, decorative shinglework, three porches (Section 7).
- Attached c.1850 appendages north: 1.5-story gable wing, 1.5-story gable-front horse barn, c.1910 one-story shed garage; clapboard, asphalt shingles, twin brick ridge chimneys main block.
- Front east central entrance under broad one-bay gable Queen Anne porch with spindle balustrade/turned posts. Footprint plan matches main block + appendage chain.

## Match decision

confident (nearest footprint 3.6m, score 36.4). Chosen 65335a27-cc48-4d23-bcc4-001f40650b11 score 36.4, dist 3.6m,
area 212.1m2, Overture height 6.6, name None,
evidence ['dist 3.6m']. Anchor = footprint ring vertex-mean
(-72.57934455833333, 44.21095300833333), never the NRHP point [-72.57942400799993, 44.21105639600006].
Footprint problem: footprint merges house/wing/barn/garage; modelled as main block + appendage block.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.4m from 1.5 stories; Overture height 6.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Walls corrected to white clapboard; broad one-bay gable Queen Anne entrance porch with turned posts and spindle balustrade plus the two further porches rebuilt with posts instead of thin slabs; diagonal-gable/shinglework panels and decorative shingle band added, twin chimneys retained, 5x3-bay front regularised. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 310921, sha256 34476f9dd2921e05e7ad65b5e9ffde96682719d8dc1c794f7f12c60ec9645fa2.
