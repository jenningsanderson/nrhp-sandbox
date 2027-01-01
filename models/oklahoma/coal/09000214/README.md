---
nrhp_ref: 09000214
name: United States Post Office Coalgate
state: oklahoma
county: coal
city: Coalgate
address: 38 N. Main St.
gers_id: 377d912f-af8c-4d94-a107-4bbace9b0cc9
overture_version: 2
status: finished
held_reason: null
lon: -96.21781414
lat: 34.53917586
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000214
sculpt: sculpt.py
anchor:
  lon: -96.21781414
  lat: 34.53917586
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b526cc6af00d58c0f7cec36405454140f0b4464ef00d58c0d3c4967906454140d1eeeb1bf30d58c085df974407454140480845a9f30d58c08206f6f301454140c0bae0c2f00d58c0beae152301454140910832a7f00d58c04cab7c2a02454140ea3c2afeef0d58c02903acfa01454140f02a10e2ef0d58c0c93cf20703454140d9d4d40def0d58c0821a63cc0245414050f1c9d4ee0d58c05148d7f104454140b526cc6af00d58c0f7cec36405454140
  bbox:
  - -96.2179969
  - 34.5390972
  - -96.2177021
  - 34.5392843
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000214 — United States Post Office Coalgate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; exterior photo pages after mural not rendered, form from Section 7. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1940-42 US Post Office Coalgate: 1-story + basement, buff polychromatic brick, Art Moderne flat roof, nearly square plan, loading dock/small workroom rear, asymmetrical west facade with 5 windows, centered entrance, tall slender window far right, four large metal double-casement windows with surrounding panes forming band continuing on north elevation, oversized transom above entrance, chimney stack rear, buff concrete accents. Photos 1-2 mural interior viewed; exterior described in text.

## Match decision

Chosen GERS `377d912f-af8c-4d94-a107-4bbace9b0cc9` v2, score 103.9, dist 0.0 m,
area 373.1 m², sources OpenStreetMap, Microsoft ML Buildings. score 103.9 point-in-footprint + name 'Coalgate Post Office', area 373.1m2, margin 90.4.
Anchor = footprint ring vertex-mean (-96.21781414, 34.53917586), never the NRHP point
(-96.21796113599999, 34.53925020600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.7,12.7] v[-9.4,9.4] m, u at -11.8°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

Heights eave 4.6 m / total 5.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — coal/09000214 (independent judge, ok2-0/1 tranche)

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: exterior evidence is text-led (photo pages are mural interiors); flagpole is not documented in the cited Section 7 summary
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Nearly square one-story buff-brick Art Moderne block, flat roof/parapet band, asymmetrical west facade with large windows, centred entrance with oversized transom, tall slender window, north window band, rear dock and chimney follow Section 7. Regression/detail: window band regular; remove/justify flagpole, no signage invented.
