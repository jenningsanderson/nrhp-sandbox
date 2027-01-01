---
nrhp_ref: '82002481'
name: Alexander Hotel
state: georgia
county: tattnall
city: Reidsville
address: 204 W. Brazell St.
gers_id: ab266c30-0c53-4e8b-bfc8-7a45e799ef54
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.11933763
lat: 32.08582968
eave_height_m: 6.9
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002481.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002481.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002481
sculpt: sculpt.py
anchor:
  lon: -82.11933763
  lat: 32.08582968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d6613bcea38754c00d58cdcefd0a4040dbd31faba58754c021bbc106fa0a404029d3c32ba48754c08d49dae8f70a4040d64dcef5a28754c0988fff5dfa0a4040eea9413da28754c05d91f359f90a4040e9d89cdea08754c0612e4e21fc0a4040669824e0a18754c0b4f85e8dfd0a40400101c68ea18754c0a8a6c931fe0a40401163e30ba48754c0a62490b7010b4040943e6315a58754c065b1039dff0a4040d6613bcea38754c00d58cdcefd0a4040
  bbox:
  - -82.1194866
  - 32.0856906
  - -82.1191937
  - 32.0859899
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002481 — Alexander Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1892 two-story wood-frame Victorian hotel, gable roof pressed-metal shingles, brick piers, long rectangular original paralleling Brazell St with forward wing near NE end, two-story L porches flanking wing+long axis, main entrance sidelights/overlights on SE porch, 1920s NW wing with two-story porch, 1930s enclosed SW porch, German/novelty siding, 3 interior chimneys+1 exterior west, 2/2 windows+doors pediment-like moldings, decorative cut-shingle gable ends, jig-saw/spindle frieze, turned bracketed columns, turned balusters, hooded balconies. Photo 1 viewed.

## Match decision

Chosen GERS `ab266c30-0c53-4e8b-bfc8-7a45e799ef54` v2, score 55.0, dist 76.6 m,
area 438.7 m², margin 16.6 over next candidate, evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'Alexander Hotel'"],
candidate name Alexander Hotel. Anchor = footprint ring vertex-mean (-82.11933763, 32.08582968),
never the NRHP point [-82.1202677576938, 32.085945128085626].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.0×20.8 m frame (u at 320.3°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): front/side/rear openings and steps re-seated on actual main, forward-wing and enclosed-porch wall planes (no floating front plane), NW wing roofed, enclosed SW porch added. Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 6.9 m / total 9.9 m. Gaps/inference: Complex/7 contributing, matched hotel only; footprint irregular scaled; porch L simplified to front two-story porch; siding color inferred weathered wood.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 82002481 Alexander Hotel (tattnall County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Section 7 + Photo 1 viewed; render viewed.
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 2/2/3/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Front windows, door and steps float on the frame front plane, detached from the main wall and porch line behind them.
footprintProblem: wrong-shape

## Critique

Massing/roof: long gabled main block with forward wing and cross-gable is attempted, but the 1920s northwest wing extends beyond the frame and has no roof, the enclosed southwest porch is absent, and proportions are compressed into a near-square 21.0x20.9 m envelope. Openings/bays: front openings are placed at v=D2 while the main wall/porch sit at 0.72*D2, so most front windows and the entrance float in air (visible in render); side/rear windows likewise ignore wing/porch planes, and pediment-like window/door moldings are absent. Features: two porch slabs with rails, columns, brackets and four chimneys (three interior, one exterior) are present, but the two-story L porches flanking the wing, hooded balconies, jig-saw/spindle frieze, cut-shingle gable ends and brick piers are not readable. Materials/color: weathered-wood spec is a reasonable inference; pressed-metal shingle roof is generic dark. Footprint fit: named footprint with polygon overlap, but irregular 439 m2 outline vs envelope-scaled blocks that underfill it and spill beyond it - wrong shape.

## Regression / detail check

Regression/detail: stages present, candidate = stage-3. Floating openings are the detail-pass failure; window regularity itself is fine. Fix first: re-seat all openings on actual wall/porch planes, roof the northwest wing, then rebuild L porches around the forward wing.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Two-story L porches flanking forward wing/long axis simplified to a front porch, and near-square envelope compresses the long rectangular hotel in Photo 1.
footprintProblem: wrong-shape

Critique: Openings/steps re-seated on main, forward-wing and enclosed-porch planes (no floating front plane), NW wing roofed, enclosed SW porch added, four chimneys present. Gabled main/forward wing and weathered-wood/pressed-metal palette plausible; jig-saw/spindle frieze, cut-shingle gables, hooded balconies, brick piers and pediment-like moldings not readable. Matched hotel only of 7-contributing complex; name/polygon-overlap identity strong despite 76.6 m point distance.

Regression/detail check: Regression vs stage-3: floating openings, roofless NW wing and missing enclosed porch fixed, no unsupported complexity. Window regularity seated but generic; porch/balcony silhouette still weak vs photo.
