---
nrhp_ref: '82002936'
name: Cota Round Barns
state: minnesota
county: benton
city: St. Cloud
address: Co. Hwy. 48
gers_id: 08af78d3-ca3c-4ffa-b9de-dd8323b4b601
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; western barn inferred by diameter; eastern barn unmodelled
lon: -93.9472985
lat: 45.57951705
eave_height_m: 3.8
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002936.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002936.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002936
sculpt: sculpt.py
anchor:
  lon: -93.9472985
  lat: 45.57951705
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000004310316f9f7c57c05b272ec72bca46407321a00c9f7c57c02556eb692cca46404a5dd7d49e7c57c05af3e32f2dca4640a36021ce9e7c57c071491f042eca4640498be9f89e7c57c0b823f7cf2eca46408bbf92509f7c57c0110d9c7d2fca4640cc214ecc9f7c57c0b28e99fa2fca4640f558445ea07c57c02330d63730ca464031cd19f6a07c57c0e773493030ca46403ca64984a17c57c06a9a1ce32fca46400cace3f8a17c57c0a69e605a2fca46401e45e746a27c57c0e87981a32eca464036b5c766a27c57c02422a1d22dca46406b3e5354a27c57c0a28b3cff2cca4640b3bfa211a27c57c07e2b233f2cca464048f542a6a17c57c0d87624a82bca464084f9861da17c57c0baa5304a2bca4640a8a4f386a07c57c0b4722f302bca4640f6ce0df29f7c57c05b9df75a2bca46404310316f9f7c57c05b272ec72bca4640
  bbox:
  - -93.9474122
  - 45.579443
  - -93.9471927
  - 45.5795965
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; western barn inferred by diameter; eastern barn unmodelled
  sculptor_agent: mn3 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002936 — Cota Round Barns

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination description read; Photos PDF viewed)

Cota Round Barns (plural): western barn c.1921, 60 ft diameter, reinforced concrete walls, conical variation of gambrel roof, central 35 ft monolithic concrete silo, ground fenestration three doors and eighteen evenly spaced four-light windows on southern three-quarters, five small haymow doors, asphalt shingles replacing cedar, large split door south. Eastern barn 1923, bank barn slightly smaller, 44 ft silo, about 220 m east by nomination UTMs, NOT modelled. Photo 1 viewed: round concrete barn, steep conical/gambrel shingle roof, silo cap just above roof, small square windows, white door.

Evidence quality: NPS Text + Photos PDFs fetched to cache-mn3 and read/viewed
(Section 7/description text extracted, photo pages rendered and viewed).
Mapillary not used — NPS text/photos were sufficient for form; colours from
nomination text where stated, otherwise photo tone/inference flagged below.

## Match decision

Chosen score 90.0 point-in-footprint, dist 0.0 m, area 227.3 m2, diameter 17.1 m, margin 86.0. Diameter closest to western 60 ft (18.3 m) barn and silo modelled at western 35 ft; eastern barn is outside candidate set (~220 m east) and flagged unmodelled. Western identification inferred from diameter, not certain.
Chosen GERS `08af78d3-ca3c-4ffa-b9de-dd8323b4b601` v1, score 90.0, dist 0.0 m,
area 227.3 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-93.94729850, 45.57951705), never the NRHP point
(-93.94720712899999, 45.57949172300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/awning/steps, signs/crosses/
   statue as documented; lettering not modelled.

Heights eave 3.8 m / total 10.7 m from nomination description and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.68, 0.64, 0.58, 1] /
ROOF [0.32, 0.3, 0.28, 1] / ACCENT [0.18, 0.18, 0.18, 1], texture stucco.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — benton 82002936

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 4/3/3/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: black cube dormer/window blocks protrude unnaturally; western barn inferred, eastern unmodelled
footprintProblem: one-of-several

Critique: Round mass, conical roof, cupola/silo excellent silhouette. Detail: small square windows should sit flush, not cubes.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
