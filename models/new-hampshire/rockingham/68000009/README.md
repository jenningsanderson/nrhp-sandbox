---
nrhp_ref: 68000009
name: Jackson, Richard, House
state: new-hampshire
county: rockingham
city: Portsmouth
address: Northwest St.
gers_id: e1f7d328-510f-43a4-a34f-ad937819295a
overture_version: 1
status: held
lon: -70.7670798125
lat: 43.0808740875
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/68000009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/68000009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/68000009
sculpt: sculpt.py
anchor:
  lon: -70.7670798125
  lat: 43.0808740875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cb8866f915b151c071a94a5b5c8a4540069e7b0f17b151c0fa168c005d8a4540590f046d17b151c0963daeb25b8a45403592a92718b151c0e9c53f225c8a45407062a30719b151c01a564c00598a454029e4ef8318b151c073fd71b1588a4540827170e918b151c0b6f23746578a45407db7d49c17b151c0ec95687f568a4540cb8866f915b151c071a94a5b5c8a4540
  bbox:
  - -70.7671527
  - 43.0807647
  - -70.7669662
  - 43.0809632
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 68000009 — Jackson, Richard, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1664 Richard Jackson, oldest Portsmouth, 2 full storeys steep gable shingle roof east front, weathered clapboard, two-room center-chimney plan, entrance porch centre, lean-to rear sweeping nearly to ground, 18th-c wings either end (larger north shipping office) corner fireplaces, narrow leaded casement triple windows. Photo viewed south/east fronts: saltbox steep roof, massive central chimney, end wings.

## Match decision

confident: top score82.3 dist6.8 area173.0 elongated footprint matches main+wings+lean-to. Chosen GERS `e1f7d328-510f-43a4-a34f-ad937819295a` v1, score 82.3, dist 6.8 m,
area 173.0 m². Anchor = footprint ring vertex-mean (-70.7670798, 43.0808741),
never the NRHP point (-70.76695503612312, 43.080799631507446).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at 35°).
2. Openings/features: bay rhythm, doors/windows/dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, cupola/balustrade as documented.

5. Fix: end wings and rear lean-to shrunk/lowered (modelled plan ~225 m2 -> ~183 m2, toward 173 m2 footprint) restoring saltbox hierarchy; front windows rebuilt as narrow leaded triple casements; entrance porch enlarged; chimneys brick-toned.

Heights eave 5.6 m / total 9.2 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos sufficient (Photos PDF placeholder where noted; photos in Text PDF).

## Judge reviews

# Judge review — 68000009 Jackson, Richard, House
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: End wings and lean-to overfill footprint (~225 m2 modelled vs 173 m2) and rival main block; shrink wings/lean-to.
footprintProblem: too-big
Steep-gable 2-storey main block, rear lean-to sweep, end wings and massive centre chimney present, but saltbox hierarchy diluted.
Narrow leaded triple casements modelled as single wide windows; porch token.
Weathered clapboard/brown shingle palette plausible; wing corner chimneys present.
Confident elongated footprint match, yet summed block plan substantially exceeds footprint area.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Modelled plan still exceeds the 173 m2 footprint (~183 m2) and end wings/lean-to still dilute saltbox hierarchy.
footprintProblem: too-big
Improvement vs prior 2.80: wings and lean-to are shrunk/lowered, front windows are narrow leaded triple casements, porch is enlarged, and chimneys are brick-toned.
No regression vs stage 3; triple-casement regularity is evidence-based. Further wing/lean-to shrink needed for pass.
