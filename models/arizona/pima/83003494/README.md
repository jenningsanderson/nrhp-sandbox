---
nrhp_ref: '83003494'
name: University Heights Elementary School
state: arizona
county: pima
city: Tucson
address: 1201 N. Park Ave.
gers_id: 6dcab0eb-1a21-4264-b88b-bf455c5c232b
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged footprint includes courtyard, modelled
  U shrunk within it'
lon: -110.95738406
lat: 32.23771981
eave_height_m: 5.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003494.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003494.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003494
sculpt: sculpt.py
anchor:
  lon: -110.95738406
  lat: 32.23771981
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000200000009000000d542249e47bd5bc08fab915d691e40409a27d71448bd5bc07136c247691e4040bd8a8c0e48bd5bc0494dbb98661e40402da74e513fbd5bc0d707a3a3661e40403fe42d573fbd5bc00056478e741e404076c4211b48bd5bc0eeea5564741e40409a27d71448bd5bc0efdc20ff711e4040b2df6ea447bd5bc0efdc20ff711e4040d542249e47bd5bc08fab915d691e404007000000dd0e684444bd5bc01aec3ce0701e4040f75f426040bd5bc055a8c9e7701e40404442a55b40bd5bc0d0ae8c576a1e40402b22799d43bd5bc0be71ad516a1e404060c20d9d43bd5bc0d6fb32bd691e40402af1ca3f44bd5bc0ac7c85bb691e4040dd0e684444bd5bc01aec3ce0701e4040
  bbox:
  - -110.957526
  - 32.237506
  - -110.9569896
  - 32.237932
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: merged footprint includes courtyard,
    modelled U shrunk within it'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003494 — University Heights Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. Mission Revival stuccoed-brick school 1917/21/30, interior courtyard framed by arcades on three sides, east elevation ten-arch arcade with red clay tile shed roof, curvilinear parapets with star ventilators and five arched niches at open end bays, west five-bay facade with central portico and stepped parapet, classroom triple-sash window groups high on north/south, tall chimney north, hexagonal courtyard fountain.

## Match decision

score 39.3 dist 0.7m area 1772.9m2; footprint is merged solid incl. courtyard, modelled as U around open court; identity_held merged footprint. Chosen GERS `6dcab0eb-1a21-4264-b88b-bf455c5c232b` v3, score 39.3, dist 0.7 m,
area 1772.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.95738406, 32.23771981), never the NRHP point (-110.95712843899997, 32.237813807000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 46×49 m modelled block on footprint axes
   (u at -90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 4/3.5/4/4/2.5, footprintProblem merged -- courtyard-including footprint cap unfixable, no GERS/footprint change): curvilinear parapets rebuilt as fine panelized curves (37 panels, not stepped), denser evidenced classroom openings on outer walls. Regression vs stage-3: U/court, arcade, niches, chimney, fountain unchanged; no openings over courtyard notch.

Palette wall [0.88, 0.82, 0.7, 1] / roof [0.6, 0.3, 0.18, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 5.4 m / total 6.8 m — Eave 5.4m/total 6.8m: one story over basement north + parapets, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 83003494 University Heights Elementary School

Scores: 4/3.5/4/4/2.5 = 3.60
Verdict: HELD
Largest discrepancy: merged solid footprint includes the courtyard, so footprint fit is capped despite the modelled U
footprintProblem: merged

## Critique
U around open court, ten-arch east arcade with tile shed, five niches and curvilinear parapets with star vents at end bays, west portico/stepped parapet, high classroom window groups, tall north chimney and hexagonal fountain are all legible and documented. Stucco cream/tile palette in sculpt.py. Identity is the school, but the Overture footprint is a merged solid including courtyard (1772.9 m2); modelled ranges shrink inside it, hence footprint 2.5.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: arcade/niche rhythm regular; bowties are renderer painter-sort, not geometry. Flat range roofs pale inset, dark glass, no unevidenced dormers/signage; chimney documented; parapet curves stepped in panels but legible at this scale.

## Re-judge (stage-5 candidate, independent)

Final scores: 4/3.5/4/4/2.5 = 3.60
Verdict: HELD
Largest discrepancy: merged solid footprint includes the courtyard, so footprint fit remains capped despite the modelled U
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Fine panelized curvilinear parapets (37 panels in sculpt.py) now read as smooth curves in both views, and denser outer classroom openings are regular. U around open court, ten-arch east arcade with tile shed, five niches, star vents, west portico/stepped parapet, tall chimney and hexagonal fountain remain legible and documented; stucco cream/tile palette in sculpt.py. Identity is the school but the Overture footprint is a merged solid including courtyard, unchanged by the fix.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3, parapet stepping removed and openings denser with no openings over the courtyard notch; arcade/niche rhythm regular, bowties painter-sort. No unevidenced dormers/signage; chimney documented.
