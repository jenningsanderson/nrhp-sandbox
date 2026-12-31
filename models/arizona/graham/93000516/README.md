---
nrhp_ref: '93000516'
name: Columbine Work Station
state: arizona
county: graham
city: Safford
address: AZ 366 SW of Safford, Coronado NF
gers_id: 57d5afb5-6b3e-4cc0-9e29-baa163745304
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive nearest unnamed 14.8m
lon: -109.91367628
lat: 32.70363988
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000516
sculpt: sculpt.py
anchor:
  lon: -109.91367628
  lat: 32.70363988
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000021be5d40797a5bc05017ceda125a4040bb09be697a7a5bc0f0e082c7125a4040c1f7a34d7a7a5bc0abd09be50d5a404027ac4324797a5bc00b07e7f80d5a404021be5d40797a5bc05017ceda125a4040
  bbox:
  - -109.9137215
  - 32.7035491
  - -109.9136439
  - 32.7037004
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive nearest unnamed 14.8m
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000516 — Columbine Work Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

c.1935 Residence 1, wood frame horizontal flushboard concrete foundation, side-gable roof corrugated metal (1987, orig wood shingle), NE gable dormer six-pane window louvered vents, exterior brick chimney SE wall, open NE porch plywood roof four wooden posts, 6/6 windows, panelled door; text Section 7 + photo viewed. Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `57d5afb5-6b3e-4cc0-9e29-baa163745304` v1, score 25.2, dist 14.8 m,
area 109.5 m², name None, sources OpenStreetMap.
nearest footprint 14.8m, unnamed; barn (2nd contributor) not modelled; identity_held
Anchor = footprint ring vertex-mean (-109.91367628, 32.70363988), never the NRHP point
(-109.91348660299997, 32.703569137000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.5×6.6 m block on footprint axes (u at -87.8°),
   gable_u roof, eave 3.2 m / total 5.4 m.
2. Openings/features: 4-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, dormer; lettering not modelled.
5. Fix round (stage-5): attached NE open porch on four posts at front-right, enlarged NE gable dormer facing front, exterior chimney on SE wall, regular 6/6 windows. Modelled block 16.5x6.6 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.74, 0.64, 0.5, 1] / roof [0.55, 0.57, 0.58, 1], texture wood, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 93000516 Columbine Work Station (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: open NE porch is modelled as a long side slab with two posts detached from the building; identity held (nearest unnamed footprint, 14.8 m)
footprintProblem: none

Evidence: c.1935 Residence 1, wood flushboard, side-gable corrugated-metal roof, NE gable dormer with six-pane window/louvered vents, exterior brick chimney, open porch on four posts, 6/6 windows. Side-gable massing, dormer, metal roof colour and footprint fit (rectangle/footprint = 0.99) are good; porch placement/posts and sparse windows fail. Palette plausible. Detail: attach four porch posts under porch roof, enlarge dormer, place chimney on SE wall; barn correctly not modelled.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: identity held (nearest unnamed footprint, 14.8 m) and porch roof reads as flat slabs; windows sparse
footprintProblem: none

Attached NE porch on four posts, enlarged gable dormer, exterior chimney and side-gable corrugated-metal roof improve stage-3; barn correctly not modelled. Below pass on identity and porch/dormer detail; wood/metal palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
