---
nrhp_ref: '98000172'
name: Bonita Store
state: arizona
county: graham
city: Bonita
address: 1 mi. NW of jct. of AZ 266 and Arizona Industrial School Rd.
gers_id: 3399436b-308c-4bb5-aa17-5ff946feeba6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.96942484
lat: 32.58955688
eave_height_m: 5.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000172
sculpt: sculpt.py
anchor:
  lon: -109.96942484
  lat: 32.58955688
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000543b1e8e097e5bc045dcf703794b404042caf4f00a7e5bc06ef9484a7a4b4040d07b084f0d7e5bc0c59ff2f9724b4040e2ec31ec0b7e5bc09c82a1b3714b4040543b1e8e097e5bc045dcf703794b4040
  bbox:
  - -109.9695623
  - 32.5894074
  - -109.9693332
  - 32.5896695
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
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

# 98000172 — Bonita Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1882 tall one-story adobe store 75.5x25.5ft, ceiling 16ft, false-brick siding over adobe, impressed metal false facade, side-gable roof wood shingle later tin, porch extension under extended roof, east addition; text Section 7 + historic photo viewed. Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `3399436b-308c-4bb5-aa17-5ff946feeba6` v1, score 52.8, dist 12.2 m,
area 254.1 m², name 'Bonita Store', sources OpenStreetMap.
footprint larger than form dims (porch/addition)
Anchor = footprint ring vertex-mean (-109.96942484, 32.58955688), never the NRHP point
(-109.96962805899994, 32.58957367700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.2×9.0 m block on footprint axes (u at 61.2°),
   gable_u roof, eave 5.6 m / total 7.4 m.
2. Openings/features: 3-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (falsefront),
   0 chimney(s), cornice band, sign; lettering not modelled.
5. Fix round (stage-5): modelled at documented 75.5x25.5 ft; full-height impressed-metal false facade with sign band and storefront bays, porch columns under extended roof attached, lower east addition. Modelled block 23.0x7.8 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.72, 0.58, 0.44, 1] / roof [0.5, 0.44, 0.38, 1], texture adobe, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 98000172 Bonita Store (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: impressed-metal false facade and storefront are only token geometry at the end of a 28.2x9.0 m block (form 75.5x25.5 ft); signage and storefront openings missing
footprintProblem: too-big

Evidence: 1882 tall one-storey adobe store, 16 ft ceiling, false-brick siding, impressed metal false facade, side-gable roof, porch under extended roof, east addition; historic photo shows tall false front, sign and open storefront porch. Long gable massing and end porch posts are broadly right, but false front reads as a thin triangle and side openings are sparse. Adobe palette plausible. Detail: build full-height false facade + sign band, storefront bays; footprint includes porch/addition.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: full-height impressed-metal false facade/sign band reads as a narrow token at the far end and storefront bays do not read; footprint includes porch/addition
footprintProblem: too-big

Documented 75.5x25.5 ft long massing, attached porch columns and lower east addition improve stage-3. Historic photo's tall false front, sign and open storefront porch remain the identity and are not yet carried; adobe palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
