---
nrhp_ref: 3
name: Husung Hardware
state: colorado
county: alamosa
city: Alamosa
address: 625 Main St.
gers_id: bd736a65-67e9-4f1b-b6eb-90d90e6d3c98
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.86668325999999
lat: 37.468523579999996
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000003.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000003.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000003
sculpt: sculpt.py
anchor:
  lon: -105.86668325999999
  lat: 37.468523579999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000c390e6d976775ac0129f3bc1febb4240ab31d75878775ac07edf64c0febb424081b2295778775ac032b0e99cfabb424099f4f75278775ac0960a8563f1bb42407cb372d476775ac0c0893265f1bb4240c390e6d976775ac0129f3bc1febb4240
  bbox:
  - -105.8667204
  - 37.4683041
  - -105.8666278
  - 37.468712
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000003 — Husung Hardware

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; lettering/tiles not modelled. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1936 Art Deco two-story red brick hardware 25x150ft flat parapet roof, terra-cotta fluted pilasters 3 storefront bays recessed beveled central entry plate glass black kickplates, transoms, frieze tiles, awning. Photo 1 viewed: Deco storefront.

## Match decision

Chosen GERS `bd736a65-67e9-4f1b-b6eb-90d90e6d3c98` v1, score 39.8, dist 25.2 m,
area 365.1 m², name Husung Hardware, sources ['OpenStreetMap']. REJECT point-in Grove Theatre; named Husung 365m2 dist25.2m score39.8 dims match.
Anchor = footprint ring vertex-mean (-105.86668325999999, 37.468523579999996), never the NRHP point [-105.86634258499998, 37.46837706900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.1×45.1 m block on footprint axes (u at 0.1°,
   front at +v), flat roof, eave 7.6 m / total 8.4 m.
2. Openings/features: 3 front bays, 2 floor(s), features: parapet canopy.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.88, 0.82, 0.72, 1],
   texture brick/terracotta. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 00000003 Husung Hardware

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed; lettering/tiles not modelled.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/2.5/2.5/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Art Deco identity absent: terra-cotta fluted pilasters, 3 storefront bays with recessed beveled entry/plate glass/transoms and frieze tiles not legible on the narrow front; long plain 2-story block.
footprintProblem: none; named footprint 45.1x8.1m vs text 45.7x7.6m
