---
nrhp_ref: '71000014'
name: Gen. Nathanael Greene Homestead
state: rhode-island
county: Kent
city: Coventry
address: 20 Taft St.
gers_id: cae454ce-40ed-4563-ac6d-927c0044d5ce
overture_version: 2
status: held
held_reason: held pending review
lon: -71.5440491
lat: 41.69427335
eave_height_m: 6.1
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000014
sculpt: sculpt.py
anchor:
  lon: -71.5440491
  lat: 41.69427335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002437d439d0e251c03cef1010ddd84440309a3a34d1e251c0c99d8834e0d8444064becd2cd3e251c0c4cce3d5ded84440595b6732d2e251c0361e6cb1dbd844402437d439d0e251c03cef1010ddd84440
  bbox:
  - -71.5441391
  - 41.6942045
  - -71.5439591
  - 41.6943422
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: 2e79d2f7-0fc9-487c-bddd-cfe69f8f279c
  judge_agent: 3078d5e1-adf6-47d1-aa02-ce2683a5ebfd
  fix_agent: 5b05ce57-3aaf-4bf2-b15d-424969fa80d1
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000014 — Gen. Nathanael Greene Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1774 (nomination) 2.5-storey five-bay rectangular clapboard farmhouse, two interior brick chimneys, random granite ashlar foundation, centre-hall four-room plan (Section 7).
- Facing east (front NE in footprint frame): central entrance eight-panel door+transom, fluted pilasters, triangular pediment dentils+fan motif; 12-light sash, second-storey windows capped by broken-out main cornice front/rear.
- Photo: white clapboard, chimneys near both ridge ends, gable end three bays + two attic windows, stone foundation. Also known as Spell Hall.

## Match decision

Chosen cae454ce named 'Spell Hall' in Overture (= Greene Homestead's historic name), score 30.0 polygon-overlap 1.00 area 127.7m2 (11.7x11.0m in rotated frame, 5 bays x 2 deep); margin by name identity over 3b20c550 ML blob south (77.9m2, irregular, too small) and named barn e9d583ea. Identity: confident by name, flagged polygon-match (117.4m from NRHP point, inside nominated polygon).
Chosen GERS cae454ce-40ed-4563-ac6d-927c0044d5ce (Overture version 2, score 30.0, dist 117.4m, area 127.7m2).
Anchor = footprint ring vertex-mean (-71.5440491, 41.69427335), never the
NRHP point (-71.54259648437194, 41.6939224747897).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.1m/ridge 9.3m from 2.5 storeys in nomination/photo; Overture height 5.67m close to eave.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering on signs/friezes is a plain band, not modelled text.

5. Stage-5 judge fix (HELD mean 3.40): near-square 11.7x11.0 m footprint is
   name-confirmed ('Spell Hall'), so documented as real rather than
   re-proportioned; gable sharpened (ridge 9.3->9.9 m, tight overhang, ridge
   cap, cornice returns, cornerboards) so roof cannot read as hip; entrance
   gains fluted pilasters, dentil row, fan-motif transom with rays;
   granite foundation raised to 0.85 m. Regression check vs stage-3: 5-bay /
   3-bay regular rhythm and paired attic windows unchanged.
   `rounds/stage-5.gltf` = candidate, rebuilt clean, rendered.

## Judge reviews

# Judge review — 71000014 Gen. Nathanael Greene Homestead

Independent critical judge (did not sculpt this model). Candidate rendered to
judge-render.png from rounds/stage-3.gltf and compared with cache-kent-2
nomination photos/text, README evidence and sculpt.py; regression/detail/
identity pass included (window regularity, bay rhythm, silhouette details,
stage-1 vs stage-3, match identity). Pass bar: mean >=3.5, no category <3,
footprint fit >=3. Ship everything with quality noted either way.

Final scores: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 4.0 (mean 3.40)
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Near-square 11.7x11.0 m plan makes gable roof read as hip/pyramid in render; documented rectangular 5-bay farmhouse proportions lost
footprintProblem: false - Overture name 'Spell Hall' confirms identity, polygon-overlap 1.00; 117.4 m from NRHP point but inside nominated polygon

Justification: Five-bay front/rear, three-bay gable ends, paired attic windows, two interior chimneys near ridge ends, central pedimented entrance and broken-cornice window caps present vs photo. But square footprint/depth equals width, so massing and roof silhouette are wrong category in most views. Entrance pilasters/dentils/fan motif only a slab+mini-gable. White clapboard/granite band plausible. Regression/detail: windows regular; identity confident by name.

Fixes: Verify footprint orientation/dimensions; if square is real, document it and sharpen gable ends/ridge so roof cannot read hip; add fluted pilasters, dentils and fan motif to entrance.

## Re-judge — stage-5 (independent, did not sculpt)

Rendered rounds/stage-5.gltf (=candidate.gltf) to rejudge-render.png; compared
with stage-3 judge-render.png, README stage-5, sculpt.py and cache-kent-2
nomination text/photo. Pass bar: mean >=3.5, no category <3, footprint >=3.

Re-judge scores: massing/roof 3.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 4.0 (mean 3.50)
Verdict: PASS
Largest discrepancy: Near-square 11.7 x 11.0 m plan with ridge raised to 9.9 m still reads steep/pyramidal from some angles vs the photo's rectangular 5-bay farmhouse with moderate roof pitch
footprintProblem: false - Overture name 'Spell Hall' confirms identity, polygon-overlap 1.00; 117.4 m from NRHP point but inside nominated polygon

Justification: Square footprint is name-confirmed and now honestly documented rather than re-proportioned; sharpened gable (tight overhang, ridge cap, cornice returns, cornerboards) makes the gable ends legible in render and it no longer reads as a plain hip as in stage-3, though pitch is now steeper than the photo - a partial trade, scored in massing. Regular 5-bay front/rear, 3-bay gable ends, paired attic windows, two interior chimneys near ridge ends and broken-cornice caps match text/photo. Entrance now has fluted pilasters, dentil row and fan-motif transom with rays; granite foundation raised to 0.85 m; white clapboard plausible. Regression/detail: bay rhythm unchanged and regular, no invented silhouette detail. Meets the bar exactly (mean 3.50, no category <3, footprint 4.0); pass is narrow and massing remains the weak category.
