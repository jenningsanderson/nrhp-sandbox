---
nrhp_ref: '97001210'
name: Arizona Rancho
state: arizona
county: navajo
city: Holbrook
address: Jct. of Tovar and Apache Sts.
gers_id: 9a493124-222f-4b37-8e84-9455c3970c63
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.16134606
lat: 34.89961373
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001210
sculpt: sculpt.py
anchor:
  lon: -110.16134606
  lat: 34.89961373
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000526749db538a5bc0f8cf89f32673414034c467a1538a5bc0c76d8f392a734140cef5227f558a5bc067c17a922a7341403fdc7af2558a5bc035c69805247341400c790437528a5bc01e9e6f5523734140002a0b15528a5bc0cf2802412573414059a08268528a5bc0db60f25025734140474c9a50528a5bc063b48eaa26734140526749db538a5bc0f8cf89f326734140
  bbox:
  - -110.1614958
  - 34.8995158
  - -110.1612599
  - 34.8997367
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001210 — Arizona Rancho

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Rambling multistory plastered-adobe hotel/rancho, limestone foundation, steep hipped wood-shake roof + gabled dormers (orig six, 1/1), 2/2 windows Greek Revival lintels, two-story flat-roof parapet wing with canales (L plan), Pueblo Revival stucco/veranda modifications, signage. Photo 6 south front viewed.

## Match decision

Chosen GERS `9a493124-222f-4b37-8e84-9455c3970c63` v2, score 90.0, dist 0.0 m,
area 340.5 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint area340.5, bbox21.5x24.4m complex L; main hip block + flat wing modelled as subsets, complex flagged.
Anchor = footprint ring vertex-mean (-110.16134606, 34.89961373), never the NRHP point
(-110.16147215499996, 34.89957920100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.5×24.4 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): all windows moved from the complex bbox frame onto the modelled main-block/wing walls (wing south winding corrected), dormers completed to the documented six (3 S + 3 N), veranda/sign band attached to the south walls with deck, canales and Greek Revival lintels added. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 6.8 m / total 10.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 97001210 Arizona Rancho

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/1/2/4/2 = 2.40
Verdict: HELD
Largest discrepancy: windows, veranda and sign band float detached off the modelled subsets (placed on full complex bbox segments); three dormers instead of the original six
footprintProblem: complex

## Critique
Steep hipped main block plus two-story flat-roof parapet wing in an L, stucco walls, gabled dormers, veranda and sign band match the rambling plastered-adobe hotel description in intent and the point-in-footprint complex match is strong. In the render openings/veranda/sign are detached in space, canales and Greek Revival lintels are absent, and dormer count is half the documented six. Footprint is a complex L; subsets do not fill it.

## Regression / detail check
Window rhythm coded regular but detached; silhouette hip+flat wing correct in outline; signage band present unlettered, dormers under-counted, chimney present.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: complex L footprint modelled as subsets that do not fill it; veranda/sign band attached but unlettered and canales/lintels small
footprintProblem: complex

### Critique
Steep hipped main block, six dormers (3 S + 3 N), two-story flat parapet wing, stucco walls, veranda and sign band match rambling adobe hotel evidence.

### Regression / detail check
Detached windows/veranda regression fixed vs stage-3; dormer count completed to six, window rhythm regular, signage band present unlettered, chimney present.
