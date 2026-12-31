---
nrhp_ref: '87002566'
name: Horowitz, Joe, House
state: arizona
county: graham
city: Safford
address: 118 Main
gers_id: c17e8d68-e510-4245-80cd-4e6df733acb8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.70857582
lat: 32.83350014
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002566
sculpt: sculpt.py
anchor:
  lon: -109.70857582
  lat: 32.83350014
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001acc1594586d5bc0cecc823fb26a4040a8c5e0615a6d5bc022cbdd42b26a4040908312665a6d5bc072f096f5ac6a4040382adc97586d5bc01ff23bf2ac6a40401acc1594586d5bc0cecc823fb26a4040
  bbox:
  - -109.7086425
  - 32.8334029
  - -109.7085314
  - 32.8335651
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002566 — Horowitz, Joe, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1928 Western Colonial Revival brick 50x40ft, hip roof wood shingle exposed rafters, 1/1 windows, central wood door, open porch no rail posts/pilasters under gable roof, arched ventilator in gable; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `c17e8d68-e510-4245-80cd-4e6df733acb8` v2, score 53.3, dist 6.1 m,
area 184.3 m², name 'Joe Horowitz House', sources OpenStreetMap, Microsoft ML Buildings.
2 contributing buildings; garage not modelled
Anchor = footprint ring vertex-mean (-109.70857582, 32.83350014), never the NRHP point
(-109.70849259599999, 32.83335915300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.9×10.3 m block on footprint axes (u at 89.7°),
   hip roof, eave 3.4 m / total 5.8 m.
2. Openings/features: 5-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, vent; lettering not modelled.
5. Fix round (stage-5): attached gable-roof open porch on posts/pilasters; arched ventilator moved into porch pediment; unevidenced chimney removed. Modelled block 17.9x10.3 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.58, 0.34, 0.27, 1] / roof [0.4, 0.34, 0.29, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002566 Horowitz, Joe, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: open porch with posts/pilasters under a gable roof is absent — its posts float detached in air beside the house, and the arched gable ventilator reads as a floating disc
footprintProblem: none

Evidence: 1928 Western Colonial Revival brick 50x40 ft, hip roof, exposed rafters, central door, open porch, arched ventilator. Hip massing and footprint fit are reasonable (rectangle/footprint = 1.00, footprint area matches form). Openings sparse; porch/vent defects dominate. Brick palette plausible. Detail: attach porch roof/posts, place vent in gable, regularise 1/1 windows.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: gable-roof open porch and arched ventilator are not readable on the rendered elevations; modelled 17.9x10.3 m vs form 50x40 ft proportions
footprintProblem: none

Detached posts/floating vent disc are gone and hip massing/footprint fit are reasonable, windows more regular. Porch posts/pilasters and vent must be verifiable, not just claimed on the far elevation; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
