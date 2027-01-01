---
nrhp_ref: '80001082'
name: Glascock County Courthouse
state: georgia
county: glascock
city: Gibson
address: Main St.
gers_id: 07e0ea59-3a67-4793-bccf-fdaa4a149f9d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.59463278
lat: 33.23309875
eave_height_m: 7.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001082
sculpt: sculpt.py
anchor:
  lon: -82.59463278
  lat: 33.23309875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000017e64efa0ca654c0f02f270dda9d40409fee97aa0fa654c007ce1951da9d404069aa27f30fa654c01dcdec4ed29d4040174273420da654c0062ffa0ad29d404017e64efa0ca654c0f02f270dda9d4040
  bbox:
  - -82.5947235
  - 33.2329725
  - -82.5945421
  - 33.233225
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: ee1e1ab6-433a-4b17-be90-514a73be551a
  judge_agent: bc2448d5-6475-4305-80ff-5a687b6cd1ac
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001082 — Glascock County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

1918 (remodelled), Neoclassically derived, long narrow two-story brick-masonry, hipped roof with gabled pavilions, projecting central front pavilion with pilastered broken-pedimented entry, second-floor Georgian Revival window, oculus in gable, paired sash under flat stone lintels flanking at each floor; broader side elevations similar, no entries; 1942 rear addition similarly detailed; brick with stone details. Photos PDF is 1-page not-digitized placeholder; Mapillary pano search 300m returned 0. TEXT-ONLY, front assumed north (+v) short end.

## Match decision

Chosen GERS `07e0ea59-3a67-4793-bccf-fdaa4a149f9d` v2, score 58.3, dist 6.7 m,
area 414.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 58.3, dist 6.7m, name-sim 1.00 exact, margin 42.4 over 1476m2 neighbour; 15.3x27.1m rectangle = long narrow plan.
Anchor = footprint ring vertex-mean (-82.59463278, 33.23309875), never the NRHP point (-82.59478410799994, 33.23314868400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, quoins/pilasters, chimneys, porch/balcony/steps, clock/oculus/disc details as documented; lettering not modelled.
5. Fix (stage-5, f-ga3): front paired sash moved from floating pavilion face onto main front wall (V1) with flat stone lintels; flush gabled pavilions added to both side elevations; broken pediment modelled as two halves with centre gap for oculus. Text-only/front-inferred caveat unchanged; no new openings, side five-bay rhythm unchanged (regression check).

Heights eave 7.4 m / total 9.8 m. Eave 7.4m/total 9.8m from two-story form + footprint scale; Overture height 6.32m noted, not blindly used. Roof colour inferred.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
Mapillary: searched only where NPS photos were not digitized (see evidence); no usable pano coverage found there, otherwise not needed.

## Judge reviews

# Judge review — 80001082 Glascock County Courthouse

Independent judge (separate from sculptor, j-ga3, cache-ga3), stage-3 candidate render vs nomination Section 7/photos in cache. LOCAL ONLY.
Scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: front flanking paired sash float beyond the narrow projecting pavilion (no wall behind them) and side gabled pavilions are missing; front orientation is inferred, text-only
footprintProblem: none

Text-only (Photos not digitized, no Mapillary in cache-ga3); judged vs Section 7. Long narrow two-story brick mass, hipped roof, central pavilion, pilasters, oculus and Georgian Revival upper window are present, and five side bays are regular. But front paired windows at the outer bays sit outside the 5.4m pavilion wall, the broken pediment is only a band, and 'gabled pavilions' plural / broader side treatment are not convincingly modelled. Brick/stone palette in code is right though render washes tan. Regression/detail: windows regular, no statue/spire confusion; oculus present, signage/chimneys not documented.
Pass bar: mean>=3.5, none<3, footprint>=3 (massing/roof, openings/bays, features, materials/color, footprint fit).

## Independent re-judge rj-ga8b-ga1 (stage-5)

Re-judge separate from sculptor/fixer. Section 7 + tranche-cache photos read
(text-only where Photos not digitized, as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and rendered with
pipeline/render_gltf_png.py, compared against evidence and stage-3 render.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit (pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: broader side elevations are largely blank/sparse versus the text's 'similar, but broader' side elevations, and front orientation remains inferred from text-only evidence
footprintProblem: none

Text-only (Photos not digitized, no Mapillary). Stage-5 verified: front paired sash now on main front wall with flat stone lintels (no longer floating beyond pavilion), flush gabled side pavilions added, broken pediment modelled as two halves with centre gap for oculus, pilastered entry and Georgian Revival window present. Long narrow two-story hipped brick mass and footprint (score 58.3, name-sim 1.00, 15.3x27.1 m) fit well. Held: side five-bay rhythm sparse/blank in render, brick pale, rear 1942 addition not differentiated, orientation inferred north. Regression vs stage-3: no new openings invented, windows regular, oculus/pediment silhouette checked, no chimneys/signage added without evidence.
