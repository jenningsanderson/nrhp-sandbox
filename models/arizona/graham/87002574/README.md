---
nrhp_ref: '87002574'
name: Olney, George A., House
state: arizona
county: graham
city: Safford
address: 1104 Central
gers_id: 11ab8210-13ff-4287-845e-da93ccb26cb9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned named 45m south
lon: -109.71157163
lat: 32.8273562
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002574
sculpt: sculpt.py
anchor:
  lon: -109.71157163
  lat: 32.8273562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000043e73576896d5bc0773e4d77e86940401e64a3bd8b6d5bc04ebf9f75e86940401e64a3bd8b6d5bc019987043e7694040c4a2d8c08c6d5bc084d89942e76940402fe301c08c6d5bc0e4767984e46940407887ca75896d5bc0a3b5fd86e46940407887ca75896d5bc04f13c7cbe4694040b4a217ff886d5bc04f13c7cbe46940407e0283ff886d5bc08f24f72ae869404043e73576896d5bc08f24f72ae869404043e73576896d5bc0773e4d77e8694040
  bbox:
  - -109.7117159
  - 32.8272863
  - -109.7114866
  - 32.8274068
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
    iteration continues; identity reassigned named 45m south
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002574 — Olney, George A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1890 Western Colonial Revival brick 2 stories 50x40ft, hip roof asphalt, plain boxed cornice, 1/1 windows focal window second story, central entry sidelights/transom, full-length porch/veranda, oval vent at pediment, corbeled brick chimney; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `11ab8210-13ff-4287-845e-da93ccb26cb9` v2, score 17.5, dist 45.1 m,
area 256.5 m², name 'George A. Olney House', sources OpenStreetMap, Microsoft ML Buildings.
named footprint 45m south chosen over nearer unnamed; identity_held
Anchor = footprint ring vertex-mean (-109.71157163, 32.82735620), never the NRHP point
(-109.71177800399994, 32.827800799000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.7×14.0 m block on footprint axes (u at -2.1°),
   hip roof, eave 6.8 m / total 8.6 m.
2. Openings/features: 5-bay front rhythm, 2 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (full),
   1 chimney(s), cornice band, vent; lettering not modelled.
5. Fix round (stage-5): shrunk to 50x40 ft; attached two-level full-length veranda, focal upper window, pediment oval vent, corbeled chimney. Modelled block 15.2x12.2 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.6, 0.38, 0.3, 1] / roof [0.42, 0.36, 0.3, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002574 Olney, George A., House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: full-length porch/veranda is missing — its posts float detached beside the 2-storey block; 21.7x14.0 m for 50x40 ft, identity held
footprintProblem: too-big

Evidence: 1890 Western Colonial Revival brick, 2 storeys, hip roof, focal second-storey window, central entry with sidelights/transom, full-length porch, oval pediment vent, corbeled chimney; photo shows two-level veranda. Hip 2-storey massing is broadly right, but veranda/vent/focal window absent and windows sparse. Brick palette plausible. Detail: veranda structure and oval vent are silhouette features.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: two-level full-length veranda, focal upper window and oval vent are barely glimpsed/unreadable; identity held (named footprint 45 m south)
footprintProblem: too-big

Documented 50x40 ft two-storey hip massing and corbeled chimney improve stage-3, detached posts gone. The veranda is the silhouette feature and must read as structure, not an edge glimpse; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
