---
nrhp_ref: '77000728'
name: Cottonwood County Courthouse
state: minnesota
county: cottonwood
city: Windom
address: 900 3rd Ave.
gers_id: 53a6892b-356e-4344-8521-aade1c6e68cc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.11708621
lat: 43.86598464
eave_height_m: 11.0
total_height_m: 25.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000728.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000728.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000728
sculpt: sculpt.py
anchor:
  lon: -95.11708621
  lat: 43.86598464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000c76c24647bc757c02a841fe6dcee45400692c19b7fc757c065129ac9dcee4540e833fb977fc757c00d9fbeafdbee4540b8c3cb7880c757c0fb61dfa9dbee454006a62e7480c757c0de205a2bdaee45402f50526081c757c03724a424daee45403555415681c757c0a4703d0ad7ee45409b4efc6280c757c04b6df310d7ee4540b290ca5e80c757c04bcf4fccd5ee454048814fbd7fc757c0338d81d0d5ee45409563b2b87fc757c076824765d4ee4540ea6ae1687dc757c0edfa6074d4ee454007c9a76c7dc757c04ba13da8d5ee45404315a3537cc757c0875dcaafd5ee45402cd3d4577cc757c02df823fbd6ee4540ea7019dc7bc757c080f67efed6ee4540792b01e77bc757c08479347adaee4540c1502c5c7bc757c06c37667edaee4540c76c24647bc757c02a841fe6dcee4540
  bbox:
  - -95.1172715
  - 43.8658568
  - -95.1169043
  - 43.8661163
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn3 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000728 — Cottonwood County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination description read; Photos PDF viewed)

1904 Neo-Classical/Renaissance Revival courthouse (O'Meyer and Thori), centre of public square, essentially rectangular mass, two storeys on high basement, monumental Corinthian porticoes on east and west principal facades, central domed tower surmounted by statue of Justice (statue, not spire), low domed corner pavilions, all facades symmetrical; deep-red sandstone rusticated basement, window arches/sills, porticoes, pilaster capitals and ball finials; buff brick principal floors/parapets; metal-sheathed domes. Photo 1 viewed: portico, arched first-floor and rectangular second-floor windows, octagonal lantern, dome and statue.

Evidence quality: NPS Text + Photos PDFs fetched to cache-mn3 and read/viewed
(Section 7/description text extracted, photo pages rendered and viewed).
Mapillary not used — NPS text/photos were sufficient for form; colours from
nomination text where stated, otherwise photo tone/inference flagged below.

## Match decision

Chosen score 90.0 point-in-footprint, dist 0.0 m, area 630.5 m2, height 13.74 m, margin 90.0. Footprint 29.5x28.7 m stepped plan; west portico protrusion clear, east portico modelled symmetrically per nomination though footprint east side is less protruding - flagged.
Chosen GERS `53a6892b-356e-4344-8521-aade1c6e68cc` v2, score 90.0, dist 0.0 m,
area 630.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-95.11708621, 43.86598464), never the NRHP point
(-95.11706576199998, 43.86603088100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/awning/steps, signs/crosses/
   statue as documented; lettering not modelled.

Heights eave 11.0 m / total 25.5 m from nomination description and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.72, 0.58, 0.42, 1] /
ROOF [0.35, 0.38, 0.36, 1] / ACCENT [0.16, 0.19, 0.22, 1], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — cottonwood 77000728

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3.5/2.5/3.5/2.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: arched bay rhythm sparse and stone/brick beige; east portico symmetric inference
footprintProblem: none

Critique: Portico columns, dome/cupola, corner turrets present. Detail: finial/statue correctly small; windows regular but sparse.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
