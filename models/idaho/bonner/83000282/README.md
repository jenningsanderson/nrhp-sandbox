---
nrhp_ref: '83000282'
name: Bernd, W. A., Building
state: idaho
county: bonner
city: Sandpoint
address: 307--311 N. 1st. Ave.
gers_id: be7a2274-bb40-4a79-84a6-5e7167ba172d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.5481292
lat: 48.27524034
eave_height_m: 8.1
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000282
sculpt: sculpt.py
anchor:
  lon: -116.5481292
  lat: 48.27524034
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000007ed7b15b15235dc0fbab6cc4382348406e0503be11235dc0cb27d0cc38234840df6124c511235dc02189038d3e2348400c8c61f316235dc0fe0e45813e2348409b2f40ec16235dc0a7ad11c1382348407ed7b15b15235dc0fbab6cc438234840
  bbox:
  - -116.5482758
  - 48.2751695
  - -116.5479579
  - 48.2753464
footprint_problem: too-big
publishable: false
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000282 — Bernd, W. A., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

W.A. Bernd Building: two-story rectangular, 60ft First Ave frontage x 80ft depth, raised parapet/sidewalls concealing flat roof, coursed light red-orange brick facade/common red sides, second story row of eight evenly spaced round-arched double-hung sash, arch bricks fanning to raised line courses, common concrete sill with scroll ends, heavy metal cornice ~2ft below roofline with modillions/dentils/panelled frieze, centred nameplate (lettering not modelled). Photo from southeast: 2-story brick block, eight arched upper windows, shopfronts/awnings below, cornice. Modelled at documented scale; footprint outline is wider in one axis (party-wall merging).

## Match decision

Top candidate score 37.5 (>=34), dist 2.5m, area 454.5m2 vs documented 446m2; NRHP point inside southern of two adjacent equal footprints. Northern twin bbf66064 (457.6m2, 8.7m) rejected as neighbouring similar building; Overture height 12.4m rejected vs two-story nomination/photo.
Match confidence: medium-high. Chosen GERS be7a2274-bb40-4a79-84a6-5e7167ba172d v1, score 37.5, dist 2.5m, area 454.5m2, evidence ['dist 2.5m'].
Anchor = footprint ring vertex-mean (-116.548129200, 48.275240340), never the NRHP point [-116.54792534699999, 48.27527150600008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3x24.4 m model on footprint axes (u at 0.4°, centre offset 0.9,1.9 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 8.1 m / total 8.8 m from nomination form, documented dimensions and photo proportion.
Wall [0.66, 0.42, 0.3, 1], roof [0.45, 0.45, 0.46, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. facade reoriented to 60ft short end, eight arched sash evenly across it, common sill, modillioned cornice/nameplate/coping, two storefronts; merged/party-wall cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Merged/party-wall inset: eight round-arched sash exactly evenly spaced and full-size across the 60ft facade, common sill, deep modillioned cornice, larger nameplate/storefronts/awnings; party-wall sides left blank so facade orientation reads. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 83000282 Bernd, W. A., Building

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 2/2/2/2/2 = 2.0
Verdict: HELD
Largest discrepancy: Eight round-arched upper windows tiny and crowded onto the short end instead of evenly spaced across the 60ft facade; slab roof, beige walls, cornice/nameplate missing
footprintProblem: merged

Documented 60x80ft two-story brick block in a party-wall-merged footprint caps footprint fit. Render reads as a plain warehouse with X shopfronts; heavy modillioned cornice and coursed brick facade absent. Facade orientation appears mirrored/short-end.

Final scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Brick colour, cornice and storefront awnings improved vs stage-3, but upper arched windows still ~5 small/crowded on short end vs eight evenly spaced across 60ft facade; party-wall merged footprint
footprintProblem: merged

Final scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Cornice/storefronts retained vs stage-5 with no regression, but eight arched sash still crowded/not legible across facade and orientation reads short-end; party-wall merged footprint
footprintProblem: merged
