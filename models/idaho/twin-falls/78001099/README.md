---
nrhp_ref: '78001099'
name: Buhl City Hall
state: idaho
county: twin-falls
city: Buhl
address: Broadway and Elm St.
gers_id: f223edad-d27e-44e5-bd8b-e2c5aeae4b24
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.76163075
lat: 42.59996525
eave_height_m: 7.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001099
sculpt: sculpt.py
anchor:
  lon: -114.76163075
  lat: 42.59996525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b439ce6dc2b05cc05dc136e2c94c4540cd9541b5c1b05cc098bf42e6ca4c4540889fff1ebcb05cc0ba10ab3fc24c45406765fb90b7b05cc0706072a3c84c45405f0ce544bbb05cc0de03745fce4c45402f6ea301bcb05cc0d2890453cd4c454026fbe769c0b05cc01c23d923d44c45406077baf3c4b05cc0374f75c8cd4c4540b439ce6dc2b05cc05dc136e2c94c4540
  bbox:
  - -114.762021
  - 42.599678
  - -114.761204
  - 42.600224
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001099 — Buhl City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Buhl City Hall: two-story Mission stucco, outset centre bay with Baroque false gable dominating facade, entry porch first floor, pair of second-story doors with large round-arch window to porch-roof balcony, circular windows flanking. All first-story openings round-arched incl two fire-house doors left rear with terra-cotta pilasters; carriage-porch entry right side. Hipped roof broken at corners by curved battlements, two asymmetrical chimneys. Photo front from east.

## Match decision

Chosen f223edad v2 score90 point-in-footprint but area1765.8m2 58.8x36.4m merged/oversize. Modelled 24x15m city-hall inset toward NRHP point, footprint_problem too-big.
Anchor = footprint ring vertex-mean (-114.76163075, 42.59996525), never the NRHP point
(-114.76146624999996, 42.59987332700007).
Overture 2026-12-16.0, GERS f223edad-d27e-44e5-bd8b-e2c5aeae4b24 v2, score 90.0,
dist 0.0m, area 1765.8m2.
footprint_problem: too-big

## Model / rounds / palette / heights

1. Massing: footprint-rooted 24.0x15.0 m model on footprint axes
   (u/front width at 133.8°, centre offset CU=6.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Hip roof lowered behind curved-battlement corner piers (ridge 8.7 m, not a dominant red mass); outset centre bay with Baroque false-gable profile, entry porch with balcony arch and circular flankers; round-arch first-story openings throughout incl. fire doors on the left side wall with terra-cotta pilasters and carriage porch on the right; two asymmetrical chimneys only; side/rear elevations fenestrated. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: too-big — cap stands; 24x15 m city-hall inset toward the NRHP point in the merged footprint, position approximate.

Heights eave 7.4 m / total 9.6 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.87, 0.82, 0.74, 1], roof [0.5, 0.34, 0.28, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture stucco.
Gaps: Inset approximate; curved battlements as corner piers; hip roof (not slab/gable) per text. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2.5/3/2.5/3.5/2.5 = 2.80. Largest discrepancy: Oversize inset with dominant red hip roof; Baroque false gable/battlements missing. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: too-big — cap stands; 24x15 m city-hall inset toward the NRHP point in the merged footprint, position approximate.

## Fix round (stage 6, 2026-12-31)

Footprint-capped (too-big merged footprint): red hip roof lowered/tightened so the facade dominates, Baroque false gable made solid with tile coping profile, curved battlements given stepped corner caps, carriage porch posts/beam enlarged. Cap stands.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
