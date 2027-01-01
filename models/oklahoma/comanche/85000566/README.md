---
nrhp_ref: '85000566'
name: First Christian Church
state: oklahoma
county: comanche
city: Lawton
address: 701 D Ave.
gers_id: 70405f30-919d-46d3-a7f3-cb701b4464d6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.39882179
lat: 34.60442069
eave_height_m: 9.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000566
sculpt: sculpt.py
anchor:
  lon: -98.39882179
  lat: 34.60442069
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000050b86812869958c00f249463574d4140b75b374a839958c0e5a4e661574d4140583cf548839958c0ed7607c25f4d414094467133819958c058b730c15f4d4140cae60533819958c032bb383b634d4140000979f38a9958c01b796a3f634d4140cb68e4f38a9958c046bcd0b7604d41409686d0f7899958c0b1fcf9b6604d4140f5a512f9899958c0d2bdf330594d41408658fd11869958c0a93e462f594d414050b86812869958c00f249463574d4140
  bbox:
  - -98.399106
  - 34.6042292
  - -98.3985107
  - 34.6045913
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000566 — First Christian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

First Christian Church 1929 three-story Gothic Revival brick, pitched intersecting-ridge cross roof composition shingles, brick gables/parapets, compound Gothic arch main entry, twelve-section stained-glass rose window above, narrow Gothic windows, buttresses, broken parapet limestone finials/caps/sills, five two-story Gothic stained windows each sanctuary side, east side Gothic entry, one brick chimney. Section 7 read; Photos viewed.

## Match decision

score 90 point-in-footprint, margin 73.4; 1545.8m2 incl. wings/1958 education building west; identity confident, complex flag.
Chosen GERS `70405f30-919d-46d3-a7f3-cb701b4464d6` v2, score 90.0, dist 0.0 m,
area 1545.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-98.39882179, 34.60442069), never the NRHP point [-98.39874746299995, 34.604455880000046].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 54.54×39.98 m on footprint axes (u at 179.9°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): rose/disc window centred on front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("cross-plan/wings approximated by steep gable over merged footprint; rose window/buttresses weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 9.0 m / total 14.5 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 85000566 First Christian Church
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: cross-plan/wings approximated by steep gable over merged footprint; rose window/buttresses weak
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: First Christian Church 1929 three-story Gothic Revival brick, pitched intersecting-ridge cross roof composition shingles, brick gables/parapets, compound Gothic arch main entry, twelve-section stained-glass rose window above, narrow Gothic windows, buttresses, broken parapet limestone finials/caps/sills, five two-story Gothic stained windows each sanctuary side, east side Gothic entry, one brick chimney. Section 7 re Model: 1. Massing: exact Overture footprint prism, 54.54×39.98 m on footprint axes (u at 179.9°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letterin Match: score 90 point-in-footprint, margin 73.4; 1545.8m2 incl. wings/1958 education building west; identity confident, complex flag. score 90.0, dist 0.0 m, area 1545.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mea Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: cross-plan/wings approximated by steep gable over merged footprint; rose window/buttresses weak
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds rose/disc window centred on front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
