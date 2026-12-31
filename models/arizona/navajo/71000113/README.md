---
nrhp_ref: '71000113'
name: Flake, James M., House
state: arizona
county: navajo
city: Snowflake
address: Stinson and Hunt Sts.
gers_id: 568018fa-3ece-40e0-b1ab-acda8fe5ba88
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.07583162
lat: 34.5108388
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000113
sculpt: sculpt.py
anchor:
  lon: -110.07583162
  lat: 34.5108388
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006c312e0bdc845bc0644b451960414140a96c5853d9845bc0db954c0460414140f032c346d9845bc05072874d64414140085becf6d9845bc0cdef8f5264414140491c68f4d9845bc0028d881865414140bf1880fcdb845bc00ec57828654141406c312e0bdc845bc0644b451960414140
  bbox:
  - -110.0759304
  - 34.5107427
  - -110.0757615
  - 34.5108996
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000113 — Flake, James M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Two-story red-brick house, square plan, east front, two-story porch framing entry with square wood columns, second-story landing + room-size dormer with hipped-gable roof, mansard main roof with dormers, tall wood cresting, wide frieze, elaborate/sawtooth brickwork, round-arched openings, 1/1 windows. Photo south facade viewed.

## Match decision

Chosen GERS `568018fa-3ece-40e0-b1ab-acda8fe5ba88` v2, score 37.3, dist 2.7 m,
area 249.8 m², sources OpenStreetMap, Microsoft ML Buildings. score37.3 dist2.7m area249.8, margin 6.4; footprint notched/merged (porch+additions), height6.6 supports 2-story+mansard.
Anchor = footprint ring vertex-mean (-110.07583162, 34.5108388), never the NRHP point
(-110.07595760799995, 34.510864783000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5×17.3 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): main block reduced to a 10x10 m square-plan subset of the merged footprint, mansard rebuilt as two hip tiers, solid cresting slab replaced by picket cresting around the roof flat, all openings on modelled walls, porch decks/columns grounded. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 7.0 m / total 10.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 71000113 Flake, James M., House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: merged/notched 249.8 m2 footprint modelled as an oversized rectangular block; mansard roof approximated as a steep hip and cresting as a solid slab
footprintProblem: merged

## Critique
Two-story red-brick square-plan house with round-arched openings, two-story east porch, room-size dormer and frieze band are all attempted. But the footprint includes porch/additions, so the main block is too big; porch decks/columns read as floating scaffolding in the render, the mansard profile and tall picket cresting (modelled as a solid slab) are wrong, and sawtooth/horseshoe brickwork is absent.

## Regression / detail check
Arched windows regular, no overlap; silhouette mansard/cresting wrong (slab vs cresting); dormers present.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: merged/notched footprint: modelled 10x10 m subset does not fill it, two-story porch still reads scaffold-like and sawtooth/horseshoe brickwork is absent
footprintProblem: merged

### Critique
Square-plan two-story red-brick block, two-tier mansard, picket cresting, round-arched openings and room-size dormer now match evidence better.

### Regression / detail check
Mansard/cresting regression fixed (no solid slab), openings on walls; cresting silhouette correct type, porch columns thin, dormer present.
