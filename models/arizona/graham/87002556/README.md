---
nrhp_ref: '87002556'
name: Bingham, Richard, House
state: arizona
county: graham
city: Safford
address: 1208 Ninth Ave.
gers_id: dbb1e8e5-dcb6-409d-81b1-cbf8b4189418
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.71812466
lat: 32.82621584
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002556.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002556.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002556
sculpt: sculpt.py
anchor:
  lon: -109.71812466
  lat: 32.82621584
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000003ca242f56d5bc09c5324bac269404010fd7f41f76d5bc01fd61bb5c2694040875e903ef76d5bc0929d6d24bf694040b2fd1afff46d5bc00f1b7629bf694040713c9f01f56d5bc0d2c842cfc16940406b7ccb41f56d5bc0d2c842cfc1694040003ca242f56d5bc09c5324bac2694040
  bbox:
  - -109.7182163
  - 32.8261457
  - -109.7180784
  - 32.8262551
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002556 — Bingham, Richard, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1910 Western Colonial Revival, wood frame/clapboard, 1 story 30x20ft, gable roof wood shingle central brick chimney, plain box cornice, 1/1 double-hung, central entry, gable porch awning on triangular brackets; Historic Building Form+photo in Photos PDF (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `dbb1e8e5-dcb6-409d-81b1-cbf8b4189418` v2, score 37.0, dist 18.5 m,
area 149.9 m², name 'Richard Bingham House', sources OpenStreetMap, Microsoft ML Buildings.
named footprint chosen over nearer unnamed; NRHP point offset
Anchor = footprint ring vertex-mean (-109.71812466, 32.82621584), never the NRHP point
(-109.71810081699999, 32.82642262200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.4×14.9 m block on footprint axes (u at -71.9°),
   gable_u roof, eave 3.2 m / total 5.6 m.
2. Openings/features: 4-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, no extra feature; lettering not modelled.
5. Fix round (stage-5): shrunk to 30x20 ft; gable awning on brackets over central entry (no floating posts), central chimney, side screened addition. Modelled block 9.1x6.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.82, 0.78, 0.68, 1] / roof [0.45, 0.38, 0.32, 1], texture wood, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002556 Bingham, Richard, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: 15.4x14.9 m block (rectangle/footprint = 1.53) for a 30x20 ft (9.1x6.1 m) house, with porch posts detached from the building
footprintProblem: too-big

Evidence: 1910 Western Colonial Revival clapboard, 1 storey, gable roof, central brick chimney, central entry, gable porch awning on brackets; photo shows front gable entry and side screened addition. Render roof reads as a large hip/gable mass, front entry gable missing, awning on the side with floating posts. Palette plausible. Detail: chimney present but small; window rhythm sparse/irregular.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: oversized irregular front windows and a token gable awning; side screened addition unreadable, block centred inside an oversized footprint
footprintProblem: too-big

Documented 30x20 ft size, steep gable, central chimney and attached awning fix the detached posts. Window scale/rhythm and entry identity remain weak; clapboard palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
