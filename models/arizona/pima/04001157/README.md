---
nrhp_ref: '04001157'
name: Robles Ranch House
state: arizona
county: pima
city: Robles Junction
address: 16130 W. Ajo Hwy
gers_id: 31e6160c-89fc-45f5-a0c1-fe8f5d21dbdd
overture_version: 2
status: finished
held_reason: null
lon: -111.30992557
lat: 32.07938455
eave_height_m: 4.2
total_height_m: 5.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001157.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001157.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001157
sculpt: sculpt.py
anchor:
  lon: -111.30992557
  lat: 32.07938455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000b8edd68dd2d35bc0fda02e52280a40400b314dc7d2d35bc02c8f24f72a0a4040ff7ff7e9d3d35bc0c0f2d6af2a0a4040f97a08f4d3d35bc00e7679292b0a4040c9f3cfc2d4d35bc02c8f24f72a0a4040812d65cfd4d35bc013059f8b2b0a4040b0dc77b1d5d35bc0b4a041542b0a4040ecaf0dcbd5d35bc0cb52a1702c0a40408657923cd7d35bc019c2d6112c0a40407a782a3bd8d35bc0f5a33c4e2c0a4040bb67b85cd8d35bc04fadbeba2a0a40405bcc7454dad35bc0ba771e262b0a4040ea865c5fdad35bc067c17a922a0a4040668e9bd0dad35bc04375ceaa2a0a4040ef5a9df7dad35bc092bc299b280a404051757e40d6d35bc015fda199270a40403317b83cd6d35bc045532c6d270a404099c8bbd9d5d35bc08d47a984270a4040459c4eb2d5d35bc076afeeb3250a404046e7a15bd4d35bc004c6fa06260a4040167a0e76d4d35bc033e83a43270a4040db4a5414d4d35bc07bdcb75a270a404040587cf9d3d35bc04cba771e260a404088abb992d3d35bc0bd2da237260a4040dbd726bad3d35bc069853309280a4040b8edd68dd2d35bc0fda02e52280a4040
  bbox:
  - -111.3102397
  - 32.0792756
  - -111.3097262
  - 32.0794812
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001157 — Robles Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

Robles Ranch House, Sonoran Revival: flat white plain-stuccoed parapet walls of varying height, concrete-brick/terra-cotta parapet caps, flat roofs, scuppers/conductor heads, projecting burnt-adobe arched entry with belt courses, angled masonry buttresses at west front corner, open framed porch east with red Mission-tile roof, irregular steel-casement windows painted turquoise (six original on south facade). Section 7 read; Photos PDF not digitized (1.9KB stub), text-only.

## Match decision

Chosen GERS `31e6160c-89fc-45f5-a0c1-fe8f5d21dbdd` v2, score 57.0, dist 0.1 m,
area 607.4 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Robles Ranch Community Center'.
score 57.0, dist 0.1m, area 607.4m2, name 'Robles Ranch Community Center'; footprint bbox 48x23m includes east restroom addition/breezeway, modelled ranch house shrunk to 42x16m centred.
Anchor = footprint ring vertex-mean (-111.30992557, 32.07938455), never the NRHP point
(-111.30999536399997, 32.07933766800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 42×16 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.94, 0.91, 0.84, 1], roof [0.62, 0.34, 0.24, 1], accent [0.2, 0.55, 0.55, 1], texture stucco —
chosen to read as documented material, not generic tan. Heights eave 4.2 m /
total 4.8 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 3/3/3/3/3=3.00 HELD): flat roof is now thin pale asphalt (trim) panels inset behind white parapet walls of varying height (4.55-5.15 m segments) with terra-cotta caps, replacing the uniform red slab; projecting entry is burnt-adobe (roof-red) with belt courses and arched opening; casements dark turquoise; open tile-roofed porch on the south facade toward the east end on posts with deck; entry on the documented south-facing entry facade; plan slimmed toward documented 160x35 ft; west buttresses rebuilt as tapered stepped prisms. Regression vs stage 3: long low block, entry projection and casement rhythm kept, no chimney/dormers. Palette wall white stucco, roof terra-cotta tile/caps/burnt adobe, accent dark turquoise casements, trim pale asphalt/deck -- asphalt reads pale via trim because roof material carries the documented tile.

## Judge reviews

# Judge review — 04001157 Robles Ranch House (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: flat roof is a uniform red slab and parapet heights are uniform, whereas the text describes white stucco parapet walls of varying height with flat asphalt roofs behind them.
footprintProblem: too-big

Critique: Text-only evidence (photos not digitized). Long low block, projecting arched burnt-adobe entry, west buttresses, turquoise casements (six south) and east tile porch are all attempted; porch placement on the front rather than the east end and the red roof palette weaken it. White wall palette is right in README though renderer shows tan. Footprint includes the later east addition/breezeway; model shrunk centred, identity itself is strong (score 57, named).

Regression/detail check: Casement rhythm is regular-ish with an entry gap, matching documented irregularity only loosely; detail check: scuppers/conductor heads present as small boxes, no invented chimney/dormers.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: casements are few and shard-like against long blank white walls, and the east tile porch sits toward the south-east rather than clearly at the east end
footprintProblem: too-big

Critique: Stage-5 fix verified (text-only evidence): thin pale asphalt roof inset behind white parapets of varying height with terra-cotta caps replaces uniform red slab; projecting burnt-adobe arched entry with belt courses, dark turquoise casements, open tile porch on posts, tapered stepped west buttresses, plan slimmed toward documented dimensions. Footprint includes later east addition/breezeway, model shrunk, footprint capped at 3.

Regression/detail check: Regression vs stage 3: long low block, entry projection and casement rhythm kept; detail check: scuppers/conductor heads small, no invented chimney/dormers.
