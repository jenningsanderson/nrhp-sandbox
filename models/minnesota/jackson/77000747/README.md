---
nrhp_ref: '77000747'
name: Jackson County Courthouse
state: minnesota
county: jackson
city: Jackson
address: 413 4th St.
gers_id: 26656da9-0e35-4131-b3e2-22ab26a87a62
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.99014265
lat: 43.62121584
eave_height_m: 11.0
total_height_m: 20.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000747.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000747.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000747
sculpt: sculpt.py
anchor:
  lon: -94.99014265
  lat: 43.62121584
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000dad7cb0061bf57c005ce082582cf45409f32480b61bf57c024f323d97ecf4540827bf9f85fbf57c07ef66dd27ecf4540765a12fb5fbf57c0e9503c1d7ecf4540c48a64d95dbf57c00798f90e7ecf4540d0ab4bd75dbf57c03c07e0b07ecf45401ec2f8695cbf57c0d7cba5a77ecf45405a677c5f5cbf57c03a57941282cf45404e8e4cd15bbf57c0e758390f82cf4540dd312bca5bbf57c0f2704c6084cf4540b3b27dc85bbf57c04527f0f384cf454054933bc75bbf57c021657a7885cf45400092448a5cbf57c09ee2827d85cf45409b560a815cbf57c0674d87a988cf45405f9445065ebf57c0cc88c1b288cf4540007503055ebf57c0ea59b51089cf45401d2fee505ebf57c013d9621289cf4540e74306a85fbf57c04f95ef1989cf4540466348a95fbf57c0fcde4b8688cf4540bc900e0f61bf57c0cc5aaf8e88cf454022cc481861bf57c069cfc02385cf45406300f26f61bf57c0927c804985cf45405dfb027a61bf57c0c30c8d2782cf4540dad7cb0061bf57c005ce082582cf4540
  bbox:
  - -94.9903245
  - 43.6210345
  - -94.9899767
  - 43.6213715
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn6 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000747 — Jackson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1908 two-storey stone/concrete Neoclassical/Renaissance Revival courthouse, raised basement on east principal facade reading as third storey, symmetrical facades, projecting central bays/corner pavilions with stone quoins, bracketed cornice + parapet, east two-storey Corinthian portico (two pairs of columns, bracketed pediment), central octagonal dome rising two more storeys with octagonal metal roof and cast-metal Justice statue, portico motif repeated on dome base faces. Photo p.1 viewed.

## Match decision

Chosen GERS `26656da9-0e35-4131-b3e2-22ab26a87a62` v2, score 90.0, dist 0.0 m,
area 852.0 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0m, area 852.0m2, margin 90 over next; footprint 28.1x37.2m with east portico projection and corner pavilions matches plan.
Anchor = footprint ring vertex-mean (-94.99014265, 43.62121584), never the NRHP point
(-94.99021934499996, 43.62124871200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 11.0 m / total 20.5 m from nomination form and
photo proportion. Gaps/inference: Window counts per facade inferred from symmetry/photo (text gives no counts); dome drum openings simplified; Justice statue as small figure mass. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — jackson 77000747

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3.5/3/3/2.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: dome/cupola and portico crude; materials beige
footprintProblem: none

Critique: Octagonal dome, portico columns, regular bays, footprint plan matches. Detail: finial present.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
