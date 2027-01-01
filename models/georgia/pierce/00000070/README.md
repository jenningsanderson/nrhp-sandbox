---
nrhp_ref: '00000070'
name: Blackshear Depot
state: georgia
county: pierce
city: Blackshear
address: 200 S. Central Ave.
gers_id: 45795ff6-5d7d-4504-910a-f95a82275201
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.24112317
lat: 31.302808
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000070
sculpt: sculpt.py
anchor:
  lon: -82.24112317
  lat: 31.302808
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000055185b08728f54c01d210379764d3f40217365506d8f54c0fdbca948854d3f40e65ab4006d8f54c0514b732b844d3f40f3565d876a8f54c00667f0f78b4d3f40dac69fa86c8f54c05b7a34d5934d3f4018b2bad5738f54c0c6c210397d4d3f4055185b08728f54c01d210379764d3f40
  bbox:
  - -82.241445
  - 31.302589
  - -82.240877
  - 31.303037
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000070 — Blackshear Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1917 one-story brick depot, long narrow form, wide-eaved hipped roof+brackets over main section, gabled-end roof over long freight portion, center track-side projection with brick parapet, brick chimneys, two-color Flemish-bond brick, 6/6 windows, wood surrounds, 4-light paneled doors+6-light transoms, elevated freight portion with wood platform 3 sides, 6300 sq ft. Photo 1 viewed.

## Match decision

Chosen GERS `45795ff6-5d7d-4504-910a-f95a82275201` v2, score 38.4, dist 1.6 m,
area 927.6 m², margin 20.0 over next candidate, evidence ['dist 1.6m'],
candidate name None. Anchor = footprint ring vertex-mean (-82.24112317, 31.30280800),
never the NRHP point [-82.24111213599997, 31.302743923000037].

## Model / stages / palette / heights

1. Massing: footprint-rooted 53.8×17.2 m frame (u at -137.5°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): rescaled plan by 0.794 linear to nomination 6,300 sq ft (585 m2) instead of 928 m2 footprint, freight windows re-seated on narrower freight wall, elevated freight platform wrapped on three sides. Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 3.9 m / total 6.4 m. Gaps/inference: Footprint 928m2 vs 585m2 nomination (platform/merged) - scaled to area, footprint fit held; track side assumed +v.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 00000070 Blackshear Depot (pierce County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Section 7 + Photos 1-2 viewed; render viewed.
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Footprint/model at 928 m2 is ~58% larger than the nomination's 6,300 sq ft (585 m2), apparently including platform/merged area.
footprintProblem: too-big

## Critique

Massing/roof: long narrow one-story form, wide-eaved hipped roof over the main section and gabled roof over the freight portion, with center track-side projection, all match text and photos in kind. Openings/bays: window/door rhythm is regular but generic; freight-section front windows sit on the main front plane ~1 m in front of the narrower freight wall, and 4-light paneled doors with 6-light transoms and wood surrounds are not differentiated. Features: brackets, two brick chimneys, parapet band on the projection and side platforms are present; platform should wrap three sides of the elevated freight portion (ends missing) and elevation is barely read. Materials/color: brick/metal palette correct; two-color Flemish bond and stringcourse are not shown. Footprint fit: score 38.4 at 1.6 m but area contradicts the nomination - too big, likely platform/merged polygon, so the whole model is overscaled.

## Regression / detail check

Regression/detail: stages present, candidate = stage-3. No window irregularity; chimney/bracket silhouette details present. Fix first: rescale/rebuild to nomination area or rematch, re-seat freight windows, wrap the platform.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint polygon is 928 m2 vs nomination 6,300 sq ft (585 m2), apparently platform/merged; model shrunk to nomination area sits inside the polygon at wrong map scale.
footprintProblem: too-big

Critique: Long narrow form, wide-eaved hip over main section, gabled freight roof, centre track-side projection/parapet, chimneys and brackets match text/Photo 1. Freight windows re-seated on narrower freight wall and elevated freight platform now wraps three sides. Two-color Flemish bond/stringcourse and door transom detail not differentiated.

Regression/detail check: Regression vs stage-3: oversize plan corrected toward nomination area and floating freight windows fixed; platform wrap is documented, not added complexity. Window rhythm regular/generic; chimneys present.
