---
nrhp_ref: '04000137'
name: Brimhall, Norman, House
state: arizona
county: navajo
city: Taylor
address: 210 S. Main St.
gers_id: 7108a805-c024-4e4a-a0d3-79ba97b1a1d8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive nearest 7.3m
lon: -110.0914443
lat: 34.4616494
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000137
sculpt: sculpt.py
anchor:
  lon: -110.0914443
  lat: 34.4616494
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000270a24cd9855bc09c7a9395153b4140f049cc58d9855bc041f50f22193b4140e983c025db855bc035bd1f12193b4140fba99619db855bc09042a385153b41400270a24cd9855bc09c7a9395153b4140
  bbox:
  - -110.0915007
  - 34.4615943
  - -110.0913879
  - 34.4617045
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive nearest 7.3m
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000137 — Brimhall, Norman, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

1.5-story Gothic-influenced stone house, gable-front-and-wing, 37x32ft + c.1915 rear addition, coursed ashlar gray/red sandstone, 12/12 gable roof galvanized panels, six gabled wall dormers, segmental-arched front window hood, front porch. Photo 1 viewed.

## Match decision

Chosen GERS `7108a805-c024-4e4a-a0d3-79ba97b1a1d8` v1, score 32.7, dist 7.3 m,
area 120.8 m², sources OpenStreetMap. score32.7 dist7.3m area120.8, nearest <=25m on Main St, assumptive; 10.4x12.2m fits 37x32ft+addition.
Anchor = footprint ring vertex-mean (-110.0914443, 34.4616494), never the NRHP point
(-110.09156898799995, 34.46156401700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.4×12.2 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): massing split into south/north wings each with its own west front gable (two distinct front gables), lower rear addition, six flush gabled wall dormers (3 N + 3 S), porch given deck and four posts. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 6.4 m / total 9.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 04000137 Brimhall, Norman, House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: gable-front-and-wing form collapsed into a single gable block — the photo shows two distinct front gables
footprintProblem: none

## Critique
Stone walls, galvanized roof, arched front window and dormers are attempted, but massing is one rectangular volume with a single roof, four roof dormers instead of six gabled wall dormers, and a floating side porch slab. The 1.5-story Gothic gable-front-and-wing composition and rear addition are not readable. Footprint dims fit 37x32 ft plus addition; match assumptive nearest on Main St.

## Regression / detail check
Windows regular; silhouette wrong (one gable vs two); dormer count/placement wrong, chimney present.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: six flush gabled wall dormers and front porch remain only partly legible in render; rear addition and Gothic detail are simplified, match assumptive nearest
footprintProblem: none

### Critique
Two distinct front gables now match gable-front-and-wing photo; stone walls, galvanized roof, arched window and dormers attempted.

### Regression / detail check
Improvement over single-block stage-3, no regression; dormer count in code six but visible rhythm sparse, chimney present, porch posts grounded.
