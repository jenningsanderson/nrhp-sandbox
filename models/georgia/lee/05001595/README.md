---
nrhp_ref: 05001595
name: Leesburg High School
state: georgia
county: lee
city: Leesburg
address: 100 Starkville Ave.
gers_id: 5dc5ad73-0112-4a91-aced-1a7a49d0745c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.16742714
lat: 31.73194
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001595.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001595.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001595
sculpt: sculpt.py
anchor:
  lon: -84.16742714
  lat: 31.73194
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000605ad427b90a55c0acadd85f76bb3f4030d63730b90a55c0af43352559bb3f40f9122a38bc0a55c04f3bfc3559bb3f40f9122a38bc0a55c0d2fc31ad4dbb3f40d3838252b40a55c032056b9c4dbb3f40ebc5504eb40a55c0088f368e58bb3f40b4e89d0ab80a55c0088f368e58bb3f40b4e89d0ab80a55c0e90df7915bbb3f40baf3c473b60a55c0481630815bbb3f40baf3c473b60a55c04a9baa7b64bb3f40b69e211cb30a55c04a9baa7b64bb3f40b69e211cb30a55c0274a42226dbb3f40fce25295b60a55c0c84109336dbb3f4014252191b60a55c0acadd85f76bb3f40605ad427b90a55c0acadd85f76bb3f40
  bbox:
  - -84.167738
  - 31.731653
  - -84.167182
  - 31.732275
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001595 — Leesburg High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

c.1922 two-story red-brick Colonial/Georgian Revival main school (complex of 5 contributing; matched footprint is main block+rear auditorium), rectangular main block, auditorium perpendicular at rear, ornamental cast-concrete front portico/recessed entry with columns+pilasters, scalloped pediment at center bay, grouped wood-frame windows, flat/parapet roof in Photo 1, covered entry awning. Photos viewed (Photo 1).

## Match decision

Chosen GERS `5dc5ad73-0112-4a91-aced-1a7a49d0745c` v2, score 90.0, dist 0.0 m,
area 1875.4 m², margin 90.0 over next candidate, evidence ['point-in-footprint', 'dist 0.0m'],
candidate name None. Anchor = footprint ring vertex-mean (-84.16742714, 31.73194000),
never the NRHP point [-84.16739493499995, 31.73191261100004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 49.5×37.9 m frame (u at 89.9°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): replaced hip/gable roofs with flat parapet roofs on main block and auditorium; side windows re-seated on actual main/auditorium wall planes. Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 7.6 m / total 8.4 m. Gaps/inference: Auxiliary campus buildings not modelled (matched building only); roof form behind parapet inferred from Photo 1; front orientation assumed +v.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 05001595 Leesburg High School (lee County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Section 7 + Photos 1-2 viewed from cache-ga6; render of candidate.gltf (=stage-3) viewed.
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 2/2/3/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Pitched hip/gable roofs replace the flat parapet roof in Photos 1-2, and side windows float off the main/auditorium walls.
footprintProblem: one-of-several

## Critique

Massing/roof: main block + perpendicular rear auditorium present, but hip roof on main block and gable on auditorium contradict the flat/parapet silhouette and scalloped center pediment in the photos. Openings/bays: grouped wide front windows are regular and roughly placed, but side windows are placed on the full frame depth and detach from the actual main/auditorium wall planes; rear is blank. Features: entry canopy with four columns and a pediment block/disc stand in for the cast-concrete portico, recessed arched entry, columns/pilasters and scalloped pediment only crudely. Materials/color: red-brick wall spec and dark roof are right in palette (wall texture renders tan in the PNG renderer, judged from spec), trim is generic. Footprint fit: point-in-footprint, T-shaped outline and T massing agree in principle, but this is one building of a five-contributing-building complex and the blocks underfill the 1875 m2 footprint.

## Regression / detail check

Regression/detail: stage-1/2/3 present, candidate identical to stage-3; no stage regression beyond the floating side windows introduced with openings. Window regularity is good on the front; silhouette detail (flat parapet, scalloped pediment, arched recessed entry) is not captured. Fix first: flat parapet roofs, then re-seat side windows on real wall planes.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Cast-concrete portico, recessed arched entry and scalloped pediment remain a flat canopy, pediment block and disc; rear/auditorium walls are near-blank.
footprintProblem: one-of-several

Critique: Flat parapet roofs now match Photos 1-2 and side windows are re-seated on main/auditorium planes (no floating windows as in stage-3). Main block + perpendicular auditorium and grouped front windows read correctly; red-brick spec correct (renderer tan). But this is one of five contributing buildings, blocks underfill the 1875 m2 T footprint, and identity features are crude.

Regression/detail check: Regression vs stage-3: hip/gable roofs and floating side windows removed, no new unsupported complexity; parapet band renders as thin lattice-like trim. Window regularity good front/sides; silhouette now flat-parapet but scalloped pediment not captured.
