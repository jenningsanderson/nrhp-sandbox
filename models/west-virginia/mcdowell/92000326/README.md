---
nrhp_ref: '92000326'
name: Pocahontas Fuel Company Store and Office Buildings
state: west-virginia
county: mcdowell
city: Jenkinjones
address: Co. Rt. 8
gers_id: 63b6765c-9ec2-4321-9526-c13d6ddb663b
overture_version: 4
status: finished
held_reason: null
lon: -81.423919375
lat: 37.2914247
eave_height_m: 9.0
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000326
anchor:
  lon: -81.423919375
  lat: 37.2914247
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004e3f4dd2215b54c09506239b50a54240474b2f7b235b54c00e43f5204ea542409c525e2b215b54c08db800344aa54240d8e610821f5b54c0147c2eae4ca542404e3f4dd2215b54c09506239b50a54240
  bbox:
  - -81.4240406
  - 37.291327
  - -81.4237981
  - 37.2915224
publishable: true
footprint_problem: partial
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000326 — Pocahontas Fuel Company Store and Office Buildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

1917 A.B. Mahood two-story brick company store (matched building; office across road not in footprint), flat roof, stone foundation, two wide concrete stair sets to platform and two entrances with large flanking display windows, five bays multipaned industrial windows facade second floor, seven-bay sides with brick pilasters, brick cornice/concrete parapet taller on facade with company name inscribed, concrete entablature with dentils, east delivery entrance, one-story rear storage building. Section 7 + Photos viewed (store long side and office across road distinguished).


## Match decision

Top candidate score 39.8, dist 0.2 m, 223.3 m2 rectangle; aspect fits store (5-bay facade, 7-bay sides) over office. Accepted for store only, flagged partial complex: office building across road excluded, rear storage approximated.
Anchor = footprint ring vertex-mean (-81.423919375, 37.2914247),
never the NRHP point [-81.42402396799997, 37.29142988700005]. Footprint 223.3 m2,
dist 0.2 m, score 39.8, sources ['Microsoft ML Buildings'],
name None. Footprint problem: partial complex: store only; office across road excluded.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.0 m, total 10.1 m. Eave 9.0 m / total 10.1 m facade parapet from two-story store photo; Overture height 4.82 m not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Held pending independent judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 92000326 Pocahontas Fuel Company Store and Office Buildings

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photos in cache-wv7 (1917 two-story brick company store, matched building only, office across road excluded; flat roof, stone foundation, two wide concrete stair sets to platform and two entrances with large flanking display windows, five bays multipaned industrial windows facade second floor, seven-bay sides with brick pilasters, brick cornice/concrete parapet taller on facade with company name inscribed, concrete entablature with dentils, east delivery entrance, one-story rear storage building); README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two-story flat-roof store on platform with taller facade parapet and rear storage volume; office building correctly excluded from the matched footprint. |
| Openings/bays | 3.5 | Five facade upper bays, two entrances with flanking display windows and seven-bay sides present; east centre delivery entrance absent. |
| Features | 3.5 | Parapet name panel, entablature with dentil brackets, side pilasters, platform and end steps present; inscription blank. |
| Materials/color | 3.5 | Brick with concrete parapet/entablature/platform is correct; stone foundation reads as trim. |
| Footprint fit | 3.5 | Score 39.8 at 0.2 m, 223.3 m2 rectangle whose aspect fits the store over the office; listing's second building is outside this footprint. |

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: East delivery entrance is missing and the inscribed parapet panel is blank, though the store's massing, bays and platform meet the bar.
footprintProblem: partial

Specific fix instructions:
- Add the east centre-bay delivery entrance and distinguish the stone foundation; record inscription lettering as not modelled if blank.
- Keep the office building excluded and flagged as the listing's second building, not merged into this footprint.
- Regression/detail pass: five/seven-bay rhythms regular, flat-parapet silhouette correct, no spire/statue-type error; no prior judged round.
