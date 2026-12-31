---
nrhp_ref: '100011435'
name: Allin, General Thomas, House
state: rhode-island
county: Bristol
city: Barrington
address: 20 Lincoln Avenue
gers_id: f983f600-9ea4-4d80-9379-7b508b1cef38
overture_version: 2
status: finished
lon: -71.33939038999999
lat: 41.74733436
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011435.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011435.pdf
  substitute_nomination: https://preservation.ri.gov/sites/g/files/xkgbur406/files/2025-02/RI_Bristol%20County_General%20Thomas%20Allin%20House_FINAL.pdf
  note: NPS Text/Photos PDFs returned placeholder PNG (not digitized); RIHPHC final
    nomination used as substitute.
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011435
sculpt: sculpt.py
anchor:
  lon: -71.33939038999999
  lat: 41.74733436
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000030d63730b9d551c027dbc01da8df444053927538bad551c063974d25a8df444053927538bad551c0abd9b91fa6df4440ae00f099b6d551c06f1d2d18a6df4440ae00f099b6d551c0df84e74aa9df44408a3bdee4b7d551c056fd005aa9df44408a3bdee4b7d551c0d2ea9a7faadf4440725298f7b8d551c0d2ea9a7faadf44402a7524f2b8d551c098906a33a9df444030d63730b9d551c098906a33a9df444030d63730b9d551c027dbc01da8df4440
  bbox:
  - -71.339491
  - 41.7472563
  - -71.3392701
  - 41.7473907
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 4a062716-7ab7-4081-aa81-664f57088824
  judge_agent: d784f185-f0d3-4dd3-87b9-d063ee2ef901
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011435 — Allin, General Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 2.5-story timber-frame south-facing main block ca.1769-1774, 40x32ft, center-chimney plan, flank-gable roof, nearly symmetrical five-bay facade, pedimented center entry, 6/6 sash.
- 2-story balloon-frame ell off west elevation 1857; small 1-story additions north and east late-19th/early-20th c.; clapboard facade, cedar shingle secondary elevations, granite foundation, brick chimney with bluestone cap.
- NPS Text/Photos not digitized (placeholder PNG returned); substitute RIHPHC final nomination PDF read (Section 7) and Photo 1 (south facades) viewed: white clapboard, red center door, main block right, lower west ell left.

## Match decision

Chosen f983f600 score 90.0 point-in-footprint dist 0 area 197m2; outline decomposes into main block + west ell + north addition as documented. Rejected b8d1f8c5 (14.5m) and others as neighbours/garage. Identity: confident.
Chosen GERS f983f600-9ea4-4d80-9379-7b508b1cef38 (Overture version 2, score 90.0,
dist 0.0m, area 197.0m2). Anchor = footprint ring vertex-mean
(-71.33939038999999, 41.74733436), never the NRHP point (-71.33935899999994, 41.74729800000006).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.0m from 2.5 stories and Photo 1 proportions; Overture height 5.73m under-reads ridge.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.

## Judge reviews

# Judge — 100011435 Allin, General Thomas, House (independent, did not sculpt)

Final scores: 4.0/3.5/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: East elevation upper floor is blank and chimneys/door are near-black instead of brick red / red door.
footprintProblem: none

Pass bar: mean>=3.5, no category<3, footprint fit>=3. Render: render.png (pipeline/render_gltf_png.py on candidate.gltf); wall texture is not shown by that renderer, so materials judged from sculpt.py palette/texture + glTF materials. Evidence: RIHPHC nomination Section 7 (NPS PDFs not digitized) + Photo 1 south facades (ph-095).

## Per-category justification
- Massing/roof 4.0: 2.5-storey flank-gable main block, lower 2-storey west ell flush on the south facade, small north/east additions — matches Photo 1 proportions and documented 40x32 ft main block (model 13.1x10.8 m, slightly generous) and ~20 ft-square ell.
- Openings/bays 3.5: South main facade is a regular symmetrical five bays with centre door and aligned upper windows; ell has two south bays, as photographed. Deductions: east elevation has only ground-floor windows (upper floor blank in render), north/rear fenestration is sparse/inferred, no cellar windows.
- Features 3.5: Pedimented centre entry, granite steps, centre ridge chimney (correctly large, ~1.5 m) and ell chimney present. Entry pediment is a small pyramid rather than a triangular pediment on pilasters; flag/door furniture not modelled (acceptable).
- Materials/color 3.5: White clapboard and grey asphalt-shingle roof are right. But both chimneys use near-black accent instead of brick, the centre door is black instead of the red door in Photo 1, and the foundation band is black instead of granite/fieldstone.
- Footprint fit 3.5: Point-in-footprint match, outline decomposes into main + west ell + north addition as documented; model plan fills the 197 m2 footprint without major overshoot, though the main block is ~15% over documented area.

## Identity assessment
Confident: score 90.0, point-in-footprint, area/plan decomposition converges with Section 7. No assumptive or wrong-footprint concern.

## Regression/detail check
Window regularity and bay rhythm are clean and symmetrical where documented; no irregular/overlapping windows, no invented ornament, chimney/dormer silhouette correct (no dormers documented, none added).

## Fix instructions (polish, not required for pass)
1. Recolour chimneys brick red-brown, centre door red, foundation granite grey.
2. Add east-elevation second-floor 6/6 windows and south cellar windows per Section 7.
3. Replace entry pyramid with a triangular pediment; trim main block toward 12.2x9.8 m if footprint allows.
