---
nrhp_ref: '100009007'
name: Lamar Elementary School
state: mississippi
county: jones
city: Laurel
address: 400 15th St. West
gers_id: bd69658f-4bb1-44b0-89f7-b13a0d5aee8c
overture_version: 4
status: finished
held_reason: null
lon: -89.12944731
lat: 31.70740054
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://www.apps.mdah.ms.gov/nom/prop/15830.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009007
sculpt: sculpt.py
anchor:
  lon: -89.12944731
  lat: 31.70740054
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b9d62835454856c06f905a7226b53f409ae2bbde474856c0930a197e26b53f402381abe1474856c0fc636bc71eb53f402376b7fc514856c0384e0af31eb53f400c34e900524856c073d30be313b53f401cbe3be8484856c08be7c7ba13b53f40a55c2beb484856c0e2e995b20cb53f40bfc7aa52444856c0eef3739e0cb53f4001892650444856c05babe23213b53f402a334a3c454856c0d828eb3713b53f40b9d62835454856c06f905a7226b53f40
  bbox:
  - -89.1300051
  - 31.7072238
  - -89.1291695
  - 31.7076186
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009007 — Lamar Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1912 two-story Prairie School, buff brick, stone foundation/ornament, low hipped roof with overhanging eaves/brackets, five-bay north facade, central entrance with LAMAR SCHOOL stone surround (lettering not modelled), twenty 9/9 windows grouped five each side at both levels, paired 2/2 above entrance, end-bay doors; 1935 one-story brick wings east/west; 1948 auditorium addition east with Art Deco zigzag/vertical fenestration, glass-block windows; rear south facade symmetrical twenty 9/9 windows. MDAH substitute nomination copy (apps.mdah.ms.gov/nom/prop/15830.pdf), labelled.

## Match decision

Chosen GERS `bd69658f-4bb1-44b0-89f7-b13a0d5aee8c` v4, score 58.2, dist 11.8 m,
area 1896.3 m², sources Microsoft ML Buildings. Score 58.2, dist 11.8m, polygon overlap, 1896.3m2, 78.9x43.9m 11-point outline; central block, wings and auditorium modelled within it.
Anchor = footprint ring vertex-mean (-89.12944731, 31.70740054), never the NRHP point
(-89.12973692129049, 31.707228022098224).

## Model / stages / palette / heights

1. Massing: footprint-rooted 78.9×43.9 m frame (u at 0°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 8.2 m / total 11.0 m from nomination/photo
proportion. Held/identity flags: MDAH substitute nomination (no NPS PDF). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Judge reviews

# Independent judge — Lamar Elementary School (100009007)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 4

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
footprintProblem: none

Largest discrepancy: 1948 auditorium is a blank tall box; its Art Deco zigzag/vertical fenestration and glass-block windows, and the central LAMAR SCHOOL surround, do not read.

## Evidence comparison

1912 two-story buff-brick Prairie School, low hip with brackets, twenty 9/9 windows each main facade, 1935 wings, 1948 auditorium (MDAH substitute nomination); model matches central block, wings, window counts, brackets and palette.

## Specific fix instructions

1. Add auditorium vertical/glass-block fenestration and zigzag trim; end-bay doors.
2. Deepen stone entrance surround and paired 2/2 above; stone foundation band.

## Regression / detail pass

Window groups regular and correct; auditorium blankness is omission.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
