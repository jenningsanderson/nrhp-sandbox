---
nrhp_ref: '87002586'
name: Woman's Club
state: arizona
county: graham
city: Safford
address: 215 Main
gers_id: 1041e613-cdd0-4f5a-acd4-b8e5e0f6ce93
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.70978486
lat: 32.83302081
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002586
sculpt: sculpt.py
anchor:
  lon: -109.70978486
  lat: 32.83302081
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c84109336d6d5bc095d7a5a1a16a4040d961a7b36e6d5bc0a71485a7a16a404056dfafb86e6d5bc0b52ad3799e6a4040d44be71e6d6d5bc00e2e1d739e6a40409eab521f6d6d5bc04489963c9e6a404064c7eb666b6d5bc008cd09359e6a4040bdca35606b6d5bc0954737c2a26a40409ec25b316d6d5bc0d003c4c9a26a4040c84109336d6d5bc095d7a5a1a16a4040
  bbox:
  - -109.7098829
  - 32.8329531
  - -109.7096787
  - 32.8330929
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002586 — Woman's Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1930 Bungalow/Period Revival rough-cut ashlar stone 40x30ft, hip roof wood shingle plain boxed cornice, 4/4 metal sash casements, double wide carved wood doors with screen, no porch; form+photo+text viewed. Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `1041e613-cdd0-4f5a-acd4-b8e5e0f6ce93` v2, score 39.0, dist 16.0 m,
area 250.9 m², name "GFWC Woman's Club of Safford", sources OpenStreetMap, Microsoft ML Buildings.
Score >=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-109.70978486, 32.83302081), never the NRHP point
(-109.70977640699999, 32.83323711300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.9×21.2 m block on footprint axes (u at 41.6°),
   hip roof, eave 3.8 m / total 6.0 m.
2. Openings/features: 4-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (none),
   1 chimney(s), cornice band, no extra feature; lettering not modelled.
5. Fix round (stage-5): shrunk to 40x30 ft (was 23.9x21.2 m bbox); regular 4/4 casement rhythm on all elevations, emphasised double carved doors, larger chimney; no porch. Modelled block 12.2x9.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.66, 0.58, 0.48, 1] / roof [0.42, 0.36, 0.3, 1], texture stone, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002586 Woman's Club (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/1/2/3/1 = 1.80
Verdict: HELD
Largest discrepancy: 23.9x21.2 m block (rectangle/footprint = 2.02) for a 40x30 ft stone clubhouse, with almost no openings on the visible elevations
footprintProblem: too-big

Evidence: 1930 Bungalow/Period Revival rough-cut ashlar stone, hip roof, 4/4 metal casements, double carved doors, no porch. Hip roof form is right in kind but plan is roughly double the form in each dimension and casements/doors barely read; chimney token-sized. Stone palette plausible. Detail: shrink to footprint/form, regularise casement rhythm, emphasise double door; no porch/signage to invent.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: casement rhythm sparse/irregular in height and double carved doors do not read; block centred inside an oversized footprint
footprintProblem: too-big

Shrinking from 23.9x21.2 m to documented 40x30 ft and larger chimney improve stage-3, correctly no porch. Rough-cut ashlar identity, 4/4 casements and door emphasis remain token; stone palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
