---
nrhp_ref: '10000518'
name: Tuzigoot Museum
state: arizona
county: yavapai
city: Clarkdale
address: Alternate US 89A HWY and Tuzigoot Rd, Tuzigoot National Monument
gers_id: 1cd520d5-756b-4555-a9c8-7b2538d740de
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.02626229
lat: 34.77022049
eave_height_m: 4.0
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000518
sculpt: sculpt.py
anchor:
  lon: -112.02626229
  lat: 34.77022049
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000e1404816b0015cc01a4927b792624140cfa4a88eb0015cc0808a99339162414071ea5e82ae015cc0da65097c8f624140d15158f3ad015cc0094092489162414000ea61c3ae015cc08ca8e4f791624140ef6d9ffaac015cc08f0bbdb49762414072214553ac015cc0e251cf2797624140ae2589caab015cc088765fdf98624140f5899702ad015cc0edf318e599624140ae22ed90ac015cc0693dd7529b6241407765170cae015cc0c2dec4909c624140e8908ab5ae015cc00358891e9d624140708802c7af015cc04cce3fb099624140773469aeae015cc0ed8387c49862414088b02b77b0015cc0ea20af0793624140e1404816b0015cc01a4927b792624140
  bbox:
  - -112.0264012
  - 34.7700038
  - -112.0261103
  - 34.7704199
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000518 — Tuzigoot Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: named candidate 27.2m, awaiting re-judge. No judge scores claimed.

## Evidence

1935-36 WPA Pueblo Revival museum, one-story irregular plan, random-ashlar sandstone veneer over cement tile, jagged/stepped parapet masking low-pitched nearly flat roof, wooden lintels over openings, enclosed entrance porch projecting from west facade, residential wing with east porch, vigas/log columns. Text read; Photos PDF placeholder.

## Match decision

Chosen GERS `1cd520d5-756b-4555-a9c8-7b2538d740de` v2, score 12.8, dist 27.2 m,
area 526.8 m², sources ['OpenStreetMap']. Named 'Tuzigoot National Monument Visitor Center' 526.8m2 at 27.2m, name convergence strong despite score 12.8; identity_held distance.
Anchor = footprint ring vertex-mean (-112.02626229, 34.77022049), never the NRHP point [-112.02664999999996, 34.77030000000008].

## Model / stages / palette / heights

1. Massing: modelled 34×17 m block on footprint axes (u at 105°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.62, 0.45, 0.32, 1], roof [0.5, 0.42, 0.34, 1], accent [0.24, 0.18, 0.12, 1], texture stone — from evidence, not generic tan.

Heights eave 4.0 m / total 4.7 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): stepped irregular front wing breaks the rectangle, alternating-height stepped parapet on front and sides, protruding viga ends, wooden lintels over front windows, door on the enclosed entrance-porch wall, residential porch roof/log columns attached to the wing wall.

## Judge reviews

# Judge — 10000518 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3/2.5/2.5/4/3.5 = 3.10
Verdict: HELD
Largest discrepancy: irregular Pueblo Revival plan rectangularised; stepped/jagged parapet, vigas and entrance/residential porches barely legible
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Low flat-roofed sandstone mass and parapet are correct type and named footprint size fits, but openings are sparse, wooden lintels/viga ends read as small posts, and irregular wings are lost. Photos placeholder; judged vs text.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: irregular Pueblo Revival plan still rectangularised under one roof plane; stepped parapet reads crenellated and vigas/porches weak, residential porch looks detached
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Stepped parapet, lintels and porch attachment improve stage-3, but parapet blocks are over-regular battlements vs jagged parapet — detail regression in character if not geometry. Stone palette correct.
