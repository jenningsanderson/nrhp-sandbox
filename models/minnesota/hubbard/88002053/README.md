---
nrhp_ref: '88002053'
name: Park Rapids Jail
state: minnesota
county: hubbard
city: Park Rapids
address: 205 W. Second St.
gers_id: 8c696b2f-6e4a-4f43-9d36-1b0a1861f314
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged-row footprint'
lon: -95.0604397
lat: 46.921216825
eave_height_m: 4.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002053
sculpt: sculpt.py
anchor:
  lon: -95.0604397
  lat: 46.921216825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000131a7739dbc357c0835c983be97547403c99243bdbc357c0e7a507aaeb75474093567c43e1c357c0162aa4a1eb75474069d7ce41e1c357c047a00b34e9754740131a7739dbc357c0835c983be9754740
  bbox:
  - -95.060624
  - 46.9211793
  - -95.0602554
  - 46.9212544
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 1.5
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: merged-row footprint'
  sculptor_agent: mn4 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88002053 — Park Rapids Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-and-half-story common-bond buff brick jail, high-pitched hip roof composition shingles, brick chimney SW corner, south facade wide segmental-arch entrance flanked by round-headed windows with rowlock sills, centered brick-fronted gable with projecting cap, blocky ears, centered roundel, corbelled cornice/piers framing signage block, rear similar brickwork with siding-covered gable; one-story flat-roof white concrete-block addition west (non-contributing, false mansard), abuts larger brick commercial building east. Section 7 + Photos viewed (south front, rear).

## Match decision

Chosen GERS `8c696b2f-6e4a-4f43-9d36-1b0a1861f314` v1, score 38.7, dist 1.3 m,
area 231.1 m², sources OpenStreetMap. score 38.7, dist 1.3m, margin 8.2; chosen 28.0x8.2m/231.1m2 is a merged commercial row strip (adjacent 28x6.8m strip north), far wider than the jail in photos. Modelled jail portion only (~13m wide, centered near NRHP point east of footprint centroid, depth extending into north strip). identity_held, footprint too-big/merged.
Anchor = footprint ring vertex-mean (-95.0604397, 46.921216825), never the NRHP point
(-95.06035973699994, 46.92116864400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0.2°, U (-1, 12), V (-4.1, 6.9)), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, chimneys, porch/pavilion/steps, signage bands as documented; lettering not modelled.

Heights eave 4.3 m / total 6.9 m. Eave 4.3/total 6.9m from photo proportion (1.5 story, high hip).
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — hubbard 88002053

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/1.5/2/2 = 2.00
Verdict: HELD
Largest discrepancy: merged commercial-row footprint; jail gable/sign and barred openings weak
footprintProblem: too-big

Critique: Hip mass/chimney present. Detail: LAND SURVEYOR sign absent.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
