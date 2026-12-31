---
nrhp_ref: '94000281'
name: Clinton Armory
state: oklahoma
county: custer
city: Clinton
address: 723 S. Thirteenth St.
gers_id: 15c0917e-0f05-44e6-8911-1415556c78e5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.97568419
lat: 35.50690574
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000281
sculpt: sculpt.py
anchor:
  lon: -98.97568419
  lat: 35.50690574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002dbfc2386ebe58c0832e8617e9c04140f4d59f0e75be58c023545f4ce9c0414089c3883375be58c006dc4eb6dcc041408f728b5473be58c08f6335a7dcc04140d738f64773be58c087c267ebe0c04140ae8ed25b72be58c0e0c5b1e4e0c041405a90775872be58c0a479b6fde1c04140b55a16026fbe58c09e46b5e3e1c04140f71b92ff6ebe58c04b5cc7b8e2c04140c295a24b6ebe58c0cedebeb3e2c041402dbfc2386ebe58c0832e8617e9c04140
  bbox:
  - -98.9759034
  - 35.5067338
  - -98.9754774
  - 35.5071197
publishable: false
footprint_problem: complex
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000281 — Clinton Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1935-37 WPA Clinton Armory, one story red brick with cast-concrete detailing, 140ft N-S x 125ft E-W. North drill hall under barrel roof, flat-roofed south offices/garage, castellated/stepped south parapet, stepped entry bay with compound arched portal, pilasters with pediment caps and diamond insets, tall narrow steel multi-light windows, west vehicle doors (4 south + 1 drill hall), north window pairs with central doors, east irregular windows, flagpole and 45th Division diamond sign over south entry. Photos 1-5 viewed.

## Match decision

Chosen GERS `15c0917e-0f05-44e6-8911-1415556c78e5` v4, score 90.0, dist 0.0 m,
area 1116.8 m², sources Microsoft ML Buildings, margin 71.4.
score 90.0 point-in-footprint; bbox 38.6x42.7m matches documented 125x140ft, but outline area 1117m2 is L-shaped missing SE quadrant (ML roof segmentation); modelled documented rectangle rooted in bbox, discrepancy flagged, not silently sculpted around.
Anchor = footprint ring vertex-mean (-98.97568419, 35.50690574), never the NRHP point
(-98.97566236099999, 35.50695075400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°,
   u -19.9..18.7 m, v -19.0..23.7 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, awnings/porch/turret/signage as documented;
   lettering not modelled.

Heights eave 5.2 m / total 8.6 m from nomination description and
photo proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient (for 100002874, photos embedded in Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 94000281 Clinton Armory
Independent judge (separate from sculptor, wave4). Evidence: cache-ok3-3 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: footprint outline L-shaped missing SE quadrant (ML segmentation) vs documented rectangle modelled from bbox; castellated parapet, compound arch portal, pilaster diamond insets and 45th Division sign barely read, red brick pale
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): WPA armory with barrel-roof drill hall, flat south offices/garage, stepped entry, flagpole and tall narrow windows present; point-in score 90 bbox matches 125x140ft.
Regression/detail check: Tall windows regular, barrel roof correct, flagpole present, no spurious dormers/chimney; sign absent.
