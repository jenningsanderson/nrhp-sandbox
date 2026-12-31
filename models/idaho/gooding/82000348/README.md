---
nrhp_ref: '82000348'
name: Thompson Mortuary Chapel
state: idaho
county: gooding
city: Gooding
address: 737 Main St.
gers_id: eab669fb-58d0-49d4-9615-50fddf99a435
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.7133565
lat: 42.93786675
eave_height_m: 4.3
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000348
sculpt: sculpt.py
anchor:
  lon: -114.7133565
  lat: 42.93786675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003ecf9f36aaad5cc03f709527107845406d533c2eaaad5cc0a27c410b09784540814067d2a6ad5cc072f8a41309784540814067d2a6ad5cc0e36bcf2c09784540f9d85da0a4ad5cc0b4e7323509784540e1968fa4a4ad5cc064ae0caa0d784540dffab0dea8ad5cc09432a9a10d784540c7b8e2e2a8ad5cc010ecf82f107845403ecf9f36aaad5cc03f70952710784540
  bbox:
  - -114.713514
  - 42.937776
  - -114.713173
  - 42.937994
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000348 — Thompson Mortuary Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: assumptive/merged match flagged; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1939 one-story Art Moderne mortuary, 35ft Main St frontage x 90ft side, irregular rectangle with projections, lower brick front outset with rounded corners and curved glass-block windows in recessed bays, centred glass/sidelighted entry between multi-light steel casements, concrete steps with streamlined rails, round metal marquee with deco crest, inset string courses, taller plain-stucco main block set back. Photo viewed from northeast.

## Match decision

Chosen 9d7ba897 v2 score13.1 dist26.9m area797.7m2: only candidate within 400m, identity by elimination, assumptive/merged flagged (outline 23x43.6m contains more than the 10.7x27.4m chapel; also second candidate for Trinity 82000349, duplicate-GERS flag - Trinity sculpted on its own nearest 37229ac0, this GERS used here). Rejected all others 400m+ away.
Anchor = footprint ring vertex-mean (-114.71191967, 42.93757862), never the NRHP point
(-114.71298504599997, 42.93768104600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7x27.4 m block on footprint axes
   (u at 90°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.3 m / total 5.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.58, 0.36, 0.28, 1], roof [0.82, 0.8, 0.74, 1], accent [0.55, 0.68, 0.66, 1], texture brick.
Gaps: Merged footprint, placement inside it approximate; rear garage/morgue and family-room projections simplified. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix + re-root (2026-12-30)
Match-bug correction: re-rooted to corrected top candidate eab669fb v2
(score 21.1, dist 18.9m, area 479.2m2); outline E-W depth 27.8m matches the
documented 90ft side, front turned east to Main St (ANG -90). Plain-stucco
main block now light stucco (wall/texture), lower brick front in brick
roof-material, rounded front corners with curved glass-block cylinders,
multi-light casements replacing arched windows, three string courses, side
projections reduced (garage/family-room outsets documented but smaller).
Cap remains: outline wider N-S than 35ft frontage (projections/adjacent mass),
placement within it approximate.

## Judge reviews

# Independent judge — 82000348

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/3/2/2 = 2.40
Verdict: HELD
Largest discrepancy: 797.7m2 outline is ~2.7x the documented 10.7x27.4m chapel, was also a Trinity candidate (duplicate-GERS flag), and placement inside it is approximate; side projections also exceed the chapel width.
footprintProblem: merged

Art Moderne round marquee/crest and long low massing are suggested, but rounded corners and curved glass-block recessed bays are replaced by plain arched windows, multi-light casements/string courses are weak, and plain stucco main block is coloured as brick.

## Independent re-judge — stage-5 (2026-12-30)

Independent judge (did not sculpt/fix). Rendered stage-3 vs stage-5
(pipeline/render_gltf_png.py; painter ordering obscures some openings, so
geometry/materials also read from sculpt.py) and compared against Section 7
text + Photos sheet in cache-tranche1-0 and corrected idaho-matches.json.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.
Regression check: stucco main block vs brick front, rounded corners/curved glass-block, multi-light casements, three string courses and reduced projections are documented fixes, not over-complication; regular three-window side rhythms are inferred. Round marquee/deco crest silhouette present.
Final scores: 3/3/4/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Symmetric full-width brick front loses documented outset-to-front-and-right / main-block-inset-right asymmetry; outline is ~24m N-S vs 10.7m documented frontage.
footprintProblem: merged — 479.2m2 outline, score 21.1 at 18.9m; 27.8m depth matches 90ft side but width/placement include projections or adjacent mass
