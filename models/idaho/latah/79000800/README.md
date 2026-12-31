---
nrhp_ref: '79000800'
name: Moscow Carnegie Library
state: idaho
county: latah
city: Moscow
address: 110 S. Jefferson St.
gers_id: 92bf7f14-940f-42dc-9fd6-809e91d2f895
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.99823283333333
lat: 46.73338151111111
eave_height_m: 6.8
total_height_m: 9.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000800.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000800.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000800
sculpt: sculpt.py
anchor:
  lon: -116.99823283333333
  lat: 46.73338151111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000016f6b4c3df3f5dc00dc2dceee55d47407e8e8f16e73f5dc0e4141dc9e55d4740f75ad07be33f5dc0c9f9ac7ce05d47400f9d9e77e33f5dc0ff40b96ddf5d474091477023e53f5dc09a057f64df5d47400892770ee53f5dc050fc1873d75d474075b0fecfe13f5dc086b3b684d75d4740e62329e9e13f5dc0343ad67be05d474076feedb2df3f5dc058b49487e05d474016f6b4c3df3f5dc00dc2dceee55d4740
  bbox:
  - -116.9984795
  - 46.7331375
  - -116.9980285
  - 46.7335795
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000800 — Moscow Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story brick Spanish Mission library, raised cutstone basement, gracefully curved/angled gables protruding above roofline, capped corner piers incorporated into gables, front portico with round-arched opening and false gable front (plain opening modelled, portico as columns+thin roof, not solid), centered steps replacing baroque side steps, large 1930s rear addition between parapeted brick walls, modern bookmobile vehicle port on south side, all first-floor windows fanlights (plain tall sash). Photos: front from southwest, rear addition from north/northeast/south.

## Match decision

Named Moscow-Latah County Library footprint, score 53; outline includes original block plus 1930s rear and modern additions, so too-big for historic building alone; historic block modelled at south/west, addition lower to north. Chosen 92bf7f14-940f-42dc-9fd6-809e91d2f895 v1 score 53.1, dist 3.9 m,
area 900.5 m2. Anchor = footprint ring vertex-mean (-116.99823283333333, 46.73338151111111),
never the NRHP point (-116.99838077099997, 46.73310656500007).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 6.4 m / total 9.55 m from nomination form, documented dimensions
and photo proportion. Wall [0.66, 0.44, 0.32, 1], roof [0.45, 0.3, 0.22, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Historic Mission block made dominant (taller, stepped curved/angled gable parapets, capped corner piers, tall arched fanlight windows, solid arched portico with false gable); merged modern slab demoted to a lower, narrower, inset parapeted rear addition plus open bookmobile canopy only. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.7, 0.46, 0.33, 1], roof [0.42, 0.3, 0.24, 1], accent [0.10, 0.14, 0.18, 1], texture brick; eave 6.8 m / total 9.55 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 79000800 Moscow Carnegie Library

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 2
- openings/bays: 2.5
- features: 2
- materials/color: 3
- footprint fit: 2
- mean: 2.30

## Verdict
HELD

## Largest discrepancy
Historic Mission block is dwarfed by a huge plain modern slab filling the merged outline; curved/angled gables, capped piers and arched portico barely read.

## footprintProblem
too-big

Brick palette, raised basement and small portico/steps present at south/west.

## Independent re-judge (stage-5 candidate)

Historic Mission block is now dominant with stepped gable parapets, capped piers, arched windows and portico; too-big footprint cap stands and addition massing remains crude.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged outline includes 1930s/modern additions and the rear addition still reads as a large plain brown-roofed slab
footprintProblem: too-big
