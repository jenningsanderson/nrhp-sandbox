---
nrhp_ref: '71000114'
name: Smith, Jesse N., House
state: arizona
county: navajo
city: Snowflake
address: 203 W. Smith Ave.
gers_id: 92ea8c15-6131-4914-bee8-cb7948208018
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.08097428
lat: 34.50815205
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000114
sculpt: sculpt.py
anchor:
  lon: -110.08097428
  lat: 34.50815205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c5bd439b2d855bc0f9f719170e414140b84e6dba2f855bc034b4a61e0e414140f30afac12f855bc03d2d9a2908414140cbd93ba32d855bc002710d2208414140c5bd439b2d855bc0f9f719170e414140
  bbox:
  - -110.0810399
  - 34.5080607
  - -110.0809086
  - 34.5082434
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000114 — Smith, Jesse N., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

1.5/2-story red-brick house, sandstone foundation, high gable roof, rear wing roof N-S, dormers flush with wall plane breaking fascia, white wood trim, double-hung windows, north porch (relocated) with 2nd-story door. Photo north facade: symmetrical, centre entry, paired dormers. Viewed.

## Match decision

Chosen GERS `92ea8c15-6131-4914-bee8-cb7948208018` v2, score 90.0, dist 0.0 m,
area 238.7 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint area238.7, margin 84.4; 11.9m front x 20.1m deep incl rear wing.
Anchor = footprint ring vertex-mean (-110.08097428, 34.50815205), never the NRHP point
(-110.08095565099995, 34.50808895200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.9×20.1 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): front reoriented: main block is the north volume with long eave facade, symmetrical bays, paired flush wall dormers breaking the fascia and a central two-level porch/balcony with second-story door; rear wing modelled as a separate lower N-S gabled volume. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 6.2 m / total 9.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 71000114 Smith, Jesse N., House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: main front orientation wrong: model is a long gable barn with dormers/porch on the short end, while the photo front is the long eave facade with paired flush dormers and central porch/balcony
footprintProblem: merged

## Critique
Red brick, white trim, regular double-hung windows and point-in-footprint match are good, but main block plus rear wing are merged into one 11.9x20.1 m volume under a single ridge, so the symmetrical north facade, flush wall dormers breaking the fascia, relocated porch and second-story door/balcony do not read. Footprint contains the building but conflates wing and main block.

## Regression / detail check
Windows regular; silhouette single long ridge wrong for front facade; dormers not flush, porch/balcony missing in render, chimney token.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: symmetrical north front with paired flush dormers and central two-level porch/balcony is on the far side and not verifiable in render; visible walls remain sparsely fenestrated
footprintProblem: merged

### Critique
Main north volume and separate lower rear N-S wing now split the merged footprint; red brick/white trim and regular windows retained.

### Regression / detail check
Massing regression fixed vs single barn-like block; dormers/porch claimed in code, chimney present, no detached openings.
