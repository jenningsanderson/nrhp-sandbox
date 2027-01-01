---
nrhp_ref: 04000538
name: Baker, Alexander, School and E.W. Backus Junior High School
state: minnesota
county: koochiching
city: International Falls
address: 900 5th St.
gers_id: 86fda92a-186d-46b0-a3ec-65f7848ac699
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.41356043
lat: 48.60115654
eave_height_m: 11.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000538.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000538.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000538
sculpt: sculpt.py
anchor:
  lon: -93.41356043
  lat: 48.60115654
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000e5e48fb37a5a57c0857afa08fc4c4840eff906cb7d5a57c055f65d11fc4c48400753ded87d5a57c0d11cfe3ff34c48402c6343377b5a57c095607138f34c484044a511337b5a57c0949cb8c1f54c484027a9a7ea795a57c0419e5dbef54c4840512855ec795a57c0412ecc9df44c4840ebbb6c857a5a57c06bad799ff44c48406839758a7a5a57c08457dcc9f14c48402be4a5f67d5a57c07e52edd3f14c4840963bd8077e5a57c03c404173e74c4840d3ef671d7a5a57c0ad855968e74c48403f30911c7a5a57c089c3e3ece74c484077418ef7745a57c0124bcadde74c48400c0165f8745a57c07ed3aa4ce74c48409c3d867d715a57c084d89942e74c48406786e86b715a57c019bb8e82f14c48408f835cf3745a57c0a875768df14c48401d273bec745a57c09aa1a7b7f54c48405a7336d3735a57c047a34cb4f54c4840423168d7735a57c0ada23f34f34c48401f926b54715a57c072e6b22cf34c48407379bd45715a57c008cfdfdffb4c4840a1dae044745a57c0d84a43e8fb4c484095b9f946745a57c0d9ac9fa3fa4c4840d9c3a8b57a5a57c0a32314b6fa4c4840e5e48fb37a5a57c0857afa08fc4c4840
  bbox:
  - -93.4139423
  - 48.6008075
  - -93.4131636
  - 48.6014425
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000538 — Baker, Alexander, School and E.W. Backus Junior High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1914 Alexander Baker School (3-storey dark-brown brick, U-plan, flat asphalt roof, modillion/dentil cornice, stone name parapet N, two corner entrances) joined south to 1936-37 E.W. Backus Junior High (3-storey Art Deco brick, U-plan, buff smooth concrete/stone recessed centre S with grooved half-columns, chevron course, inscribed name below cornice); shared wall/gym-auditorium between. Photos 1-2 viewed (S and E elevations, regular paired windows, light basement).

## Match decision

chosen candidate idx0 score 90.0 dist 0.0m area 3531.5m2 margin_vs_other 90.0 sources OpenStreetMap,Microsoft ML Buildings name=None; footprint 57.3x70.2m at 0deg. Anchor = footprint ring vertex-mean (-93.41356043, 48.60115654), never the NRHP point [-93.41348508699997, 48.60113732800005].
Identity: merged footprint: one Overture polygon covers both contributing schools + gym link; identity_held for internal division, awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 57.3×70.2 m on footprint axes (u at 0°, centre offset 0.55,-3.49), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 11.0 m / total 12.2 m from nomination form and photo proportion.
Palette wall [0.42, 0.26, 0.2, 1] roof [0.25, 0.25, 0.27, 1] accent [0.75, 0.72, 0.65, 1] texture brick.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 04000538 (mn17j, independent judge, not sculptor)

Scores: 2.5/3/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: two solid rectangular slabs fill the U-plan courtyards and the Baker/Backus entrances and half-columns are on the wrong (swapped) faces
footprintProblem: wrong-shape

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Flat roofs, 3-storey height, regular 3-row window rhythm and dark-brick palette are right in outline, and the lower gym link is present. But neither school reads as U-plan: model blocks fill the 57.3x70.2m bbox (~3,880m2 vs 3,531m2 footprint), modillion/dentil cornice and stone name parapet are reduced to plain bands, Backus buff recessed centre/chevron/grooved half-columns are thin boxes/columns placed on the +v face while the two corner doors sit on the opposite face, i.e. Baker's corner entrances and Backus's central entry appear swapped. Windows are single regular units, not the paired rhythm in photos. Chimney is documented (centre/rear) and present.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
