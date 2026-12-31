---
nrhp_ref: '93001007'
name: Cobb School
state: vermont
county: Caledonia
city: Hardwick
address: Jct. of Hardwick Town Hwy. 10 (Cobb School Rd.) and Sanborn Cemetery Rd.
gers_id: 0fed7f26-e2b5-4b2e-a506-ad14e980e261
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Five-sash oversize
  north window bank, open cupola with bell, wide frieze/entablature returns, granite foundation band and
  lowered shed ell fix the stage-3 discrepancy with no massing regression; still held because the window
  bank renders with garbled triangular panelization, corner pilasters are overscale, the shed ell is boxy,
  and identity remains assumptive-nearest (35.1 m, only candidate within 260 m).
lon: -72.341628
lat: 44.55620125
eave_height_m: 4.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001007
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Five-sash oversize
    north window bank, open cupola with bell, wide frieze/entablature returns, granite foundation band
    and lowered shed ell fix the stage-3 discrepancy with no massing regression; still held because the
    window bank renders with garbled triangular panelization, corner pilasters are overscale, the shed
    ell is boxy, and identity remains assumptive-nearest (35.1 m, only candidate within 260 m).
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
footprint_problem: 'none: ell modelled as south projection'
sculpt: sculpt.py
anchor:
  lon: -72.341628
  lat: 44.55620125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f3c64961de1552c082380f273047464030478fdfdb1552c017821c9430474640fbeb1516dc1552c0f243a51133474640be6bd097de1552c08d7e349c32474640f3c64961de1552c082380f2730474640
  bbox:
  - -72.341711
  - 44.556157
  - -72.341545
  - 44.556246
publishable: false
---

# 93001007 — Cobb School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- One-story gable-front vernacular Greek Revival school, main block c.33x37ft, massive granite-block foundation, clapboards, heavy 10-inch corner pilasters, full entablature with returns, wide frieze (Section 7).
- Asphalt gable roof with 1ft overhang, square open hipped-roof cupola with bell; oversize 1910 window bank on north side; 1-story shed ell c.1926 on south eaves side forming L-plan.
- Chosen footprint 12.3x8.5m at road junction matches documented scale.

## Match decision

assumptive-nearest (35.1m; only candidate within 260m, at Cobb School Rd/Sanborn Cemetery Rd junction, size matches). Chosen 0fed7f26-e2b5-4b2e-a506-ad14e980e261 score 4.9, dist 35.1m,
area 103.6m2, Overture height 6.7, name None,
evidence []. Anchor = footprint ring vertex-mean
(-72.341628, 44.55620125), never the NRHP point [-72.34190843299996, 44.55651463500004].
Footprint problem: none: ell modelled as south projection.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.2m/ridge 7.4m, cupola to 9.6m; Overture height 6.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.7 (massing/roof 3.0,
openings/bays 2.0, features 2.5, materials/color
2.5, footprint fit 3.5). Largest discrepancy:
Oversize 1910 north window bank absent (sparse single windows), south shed ell modelled as large flat-roofed block, cupola crude; walls tan vs white clapboards, pilasters/entablature barely read. Identity: assumptive-nearest (35.1m; only candidate within 260m, at Cobb School Rd/Sanborn Cemetery Rd junction, size matches). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Oversize 1910 north window bank built as five tall sash in a shared trim frame; cupola rebuilt open (posts, bell, hipped roof, entablature base); wide frieze, entablature returns and granite-block foundation band added; south shed ell lowered with sloped shed roof and its own window/door. Walls are white clapboard in the wall texture.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
