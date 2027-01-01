---
nrhp_ref: 02000938
name: Taralseth, K.J., Company
state: minnesota
county: marshall
city: Warren
address: 427 N. Main St.
gers_id: 260777f8-e84a-4945-a1c4-d5e29566e647
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.77343795
lat: 48.1963862
eave_height_m: 8.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000938
sculpt: sculpt.py
anchor:
  lon: -96.77343795
  lat: 48.1963862
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002d38cd4c7a3158c0475f9c532419484037ddb2437c3158c079d047742a194840bc8800f1843158c0288870822519484082035aba823158c097fa1e9a1e1948405f1ca6c7803158c0aeac7eb61f194840595cd207813158c00dc9247e201948402d38cd4c7a3158c0475f9c5324194840
  bbox:
  - -96.7737391
  - 48.1962464
  - -96.7730896
  - 48.1966081
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 1.5
  - 1.5
  - 2.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn2 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000938 — Taralseth, K.J., Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1911 two-story Tudor Revival department store, 75x140 ft, flat asphalt roof concealed by parapet of varying height/ornament, Twin City variegated brick north/east facades, light common brick south/west, molded belt courses below parapet and under second-floor windows with limestone sills; east facade symmetrical three bays (center glass storefront four large windows+transoms, three second-floor windows; outer bays double doorway with triangular pediment flanked by large windows/pilasters, three second-floor windows under continuous limestone lintel, limestone pediment with stepped gable+tracery at center peak); north facade seven bays at cornice with similar storefronts/doors/pediments; west facade six second-floor windows in three pairs, fire-escape door, small first-floor windows, brick chimney at westernmost corner rising ~4 ft above parapet, granite bumpers at south/west corners. Streets rotated ~30 deg. Photo 1 viewed (NE corner).

## Match decision

REJECTED nearest candidate 0 (score 39.1, dist 0.9 m, area 252.5 m2, 30.3x8.3 m): too small/narrow for documented 75x140 ft store - a neighbouring building. Chosen candidate 1: score 34.3, dist 5.7 m, area 996.9 m2, 42.7 m (140 ft) long x ~22.5 m (74 ft) east facade, named Rokke, Aandal & Associates (law firm occupying part per nomination rehabilitation) - size/address/name convergence decisive. SW notch in footprint (loading-dock side) preserved.
Anchor = footprint ring vertex-mean (-96.77343795, 48.19638620), never the NRHP point [-96.77318434199998, 48.19633828800005].

## Model / stages / palette / heights

1. Massing: footprint-rooted masses at frame angle 23 deg per nomination/photos.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: cornices/bands, pediments/porch/chimneys/signage slabs as documented; lettering not modelled.

Heights eave 8.4 m / total 9.8 m from documented dimensions and photo proportion.
Palette WALL [0.48, 0.24, 0.18, 1], ROOF [0.3, 0.28, 0.26, 1], ACCENT [0.85, 0.82, 0.72, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — nomination text/photos (or MN SHPO nomination for Teien) were sufficient.

## Judge reviews

# Judge review — marshall 02000938

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/1.5/1.5/2/3.5 = 2.20
Verdict: HELD
Largest discrepancy: storefront glazing and 2nd-floor bay rhythm almost absent on 140ft facade
footprintProblem: none

Critique: Long 2-story mass/footprint size converge; parapet/cornice and brick colour missing. Detail: corner entry/signage absent.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
