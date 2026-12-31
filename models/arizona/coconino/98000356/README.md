---
nrhp_ref: '98000356'
name: DelSue Motor Inn
state: arizona
county: coconino
city: Williams
address: 234 E US 66
gers_id: 7bf550ec-4e1c-424b-8927-3e334c4c42e9
overture_version: 2
status: held
held_reason: 'identity_held: assumptive, nearest rejected for U-courtyard form'
lon: -112.18519512
lat: 35.25128544
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000356
sculpt: sculpt.py
anchor:
  lon: -112.18519512
  lat: 35.25128544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000518f238cd50b5cc094e23ecd24a04140d305aba0d80b5cc0d54ad70231a041404af1f109d90b5cc0ff6d60bc30a041409dbe9eafd90b5cc0ace5ce4c30a04140fda19927d70b5cc04ce8894226a041408aa9995adb0b5cc023d1706f23a041401789bfdcdd0b5cc0a71a62612da0414011dd58f5de0b5cc0d7b8a3a42ca041406c031ce7db0b5cc0dd44888620a04140518f238cd50b5cc094e23ecd24a04140
  bbox:
  - -112.1854833
  - 35.2509926
  - -112.1849089
  - 35.2514957
publishable: false
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: assumptive, nearest rejected for U-courtyard form'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000356 — DelSue Motor Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (text+photos)

Section 7 + photo viewed: DelSue Motor Inn / Grand Motel 1936 Spanish Colonial Revival, stucco brick/block, units enclose 3 sides of courtyard open north to Route 66, verandas 4 ft with low adobe-look wall curved/arched openings square posts, hipped metal-tile roofs terracotta ~30deg, central square double unit in courtyard, 1939 office curved wall glass block + picture window, 1963 two-story room#1 with neon signs, crown sign in driveway.

## Match decision

Chosen GERS `7bf550ec-4e1c-424b-8927-3e334c4c42e9` v2, score 28.6, dist 11.4 m,
area 773.6 m², sources OpenStreetMap, candidate name Grand Motel.
Rejected nearest 69.5 m2 at 9.4 m (single small unit); chose 'Grand Motel' 773.6 m2 at 11.4 m score 28.6, U-shaped courtyard footprint, name+form convergence. Other name in nomination is Grand Motel.
Identity: identity_held: assumptive, nearest rejected for U-courtyard form.
Anchor = footprint ring vertex-mean (-112.18519512, 35.25128544), never the NRHP point
(-112.18498748199994, 35.250985367000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 112.54°,
   u -26.5..18.1 m, v -17.2..20.9 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.

Palette wall [0.82, 0.76, 0.66, 1] / roof [0.62, 0.3, 0.18, 1] / accent [0.25, 0.28, 0.3, 1], texture stucco —
from evidence materials, not generic tan. Heights eave 3.4 m / total
5.6 m. Wing eave 3.4/hip total 5.6 m one-story motel + photo; central unit similar.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 98000356 DelSue Motor Inn

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 4/3/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: verandas are arch openings cut in the courtyard walls rather than 4 ft verandas with low adobe-look walls, curved openings and square posts; identity assumptive though name+U-form converge
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + photos: Spanish Colonial Revival stucco motel enclosing three sides of a courtyard open to Route 66, hipped terracotta metal-tile roofs, central square double unit, 1939 curved glass-block office, 1963 two-story unit with neon, crown sign. U-courtyard massing, central unit, stucco/terracotta palette, curved office, sign pole/board and two-story end are recognisable; roofs are steeper than the low photo roofs, room doors/windows behind verandas and carports are missing, and arch rhythm substitutes for veranda depth.

Regression/detail: arch bays regular on all courtyard faces; crown/neon sign bands present without fake lettering, no chimneys/dormers invented. Identity cap keeps footprint at 3.
