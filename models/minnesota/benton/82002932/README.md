---
nrhp_ref: '82002932'
name: Church of Sts. Peter and Paul--Catholic
state: minnesota
county: benton
city: Gilman
address: State St.
gers_id: cd857914-2854-448f-ab1c-a77cfddd246c
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; complex: church only, school/rectory unmodelled'
lon: -93.94546304
lat: 45.7365547
eave_height_m: 9.5
total_height_m: 23.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002932.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002932.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002932
sculpt: sculpt.py
anchor:
  lon: -93.94546304
  lat: 45.7365547
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000223da0c7837c57c080a8ead44bde4640b6696caf857c57c0caae0f4647de4640a098068f807c57c0032269dc40de4640f5fb59877e7c57c0dd67f05245de4640223da0c7837c57c080a8ead44bde4640
  bbox:
  - -93.9456595
  - 45.7363544
  - -93.9452227
  - 45.7366892
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; complex: church only, school/rectory unmodelled'
  sculptor_agent: mn3 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002932 — Church of Sts. Peter and Paul--Catholic

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination description read; Photos PDF viewed)

1930 Beaux Arts basilica church (Cordelia and Olson), polychromed brick on elevated banded brick foundation; symmetrical front, central coped gable, tri-part entry portico, monumental stair, wheel window, flanking square towers with octagonal open belfries, onion domes, crosses and urns; side facades eight bays, engaged pilasters/corbels, coupled arched windows, semi-polygonal side-apse in second bay from west; semicircular rear apse with clerestory and single-story side rooms. Complex also has 1909 school south and 1924 rectory north, not modelled. Photo 1 (looking northeast) viewed: front at WNW end, SW side visible.

Evidence quality: NPS Text + Photos PDFs fetched to cache-mn3 and read/viewed
(Section 7/description text extracted, photo pages rendered and viewed).
Mapillary not used — NPS text/photos were sufficient for form; colours from
nomination text where stated, otherwise photo tone/inference flagged below.

## Match decision

Chosen candidate score 49.8, dist 6.6 m, area 581.5 m2, name 'Saints Peter-Paul Catholic Church' (name-sim 0.66); margin 49.8 over 0.0-score neighbours. Footprint is a skewed 17.8x32.5 m quad; model rectangle rooted on its axes, front WNW inferred from photo caption/view. Complex: matched church only; school and rectory flagged, not sculpted.
Chosen GERS `cd857914-2854-448f-ab1c-a77cfddd246c` v1, score 49.8, dist 6.6 m,
area 581.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-93.94546304, 45.73655470), never the NRHP point
(-93.94523194599998, 45.73657586200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 57.4°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/awning/steps, signs/crosses/
   statue as documented; lettering not modelled.

Heights eave 9.5 m / total 23.5 m from nomination description and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.48, 0.3, 0.22, 1] /
ROOF [0.25, 0.26, 0.28, 1] / ACCENT [0.16, 0.2, 0.26, 1], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — benton 82002932

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3.5/2/3/2/3 = 2.70
Verdict: HELD
Largest discrepancy: twin tower caps crude, arched openings sparse, brick beige; school/rectory in complex unmodelled
footprintProblem: one-of-several

Critique: Twin towers, nave roof, apse present. Detail: crosses present, tower belfry openings weak; windows irregular.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
