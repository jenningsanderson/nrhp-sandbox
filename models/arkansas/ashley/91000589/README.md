---
nrhp_ref: '91000589'
name: Hamburg Presbyterian Church
state: arkansas
county: ashley
city: Hamburg
address: Jct. of Cherry and Lincoln Sts.
gers_id: 172da090-bab3-444b-b542-a54fd60de7a0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.7947093
lat: 33.22551544
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000589
sculpt: sculpt.py
anchor:
  lon: -91.7947093
  lat: 33.22551544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007c4e3052def256c0cb958b42dc9c4040f0ea0bd7d9f256c05a226129dc9c4040b42e7fcfd9f256c0160dbed5df9c40400bf20e4bdef256c08780e8eedf9c40407c4e3052def256c0cb958b42dc9c4040
  bbox:
  - -91.7948194
  - 33.2254688
  - -91.7945441
  - 33.2255839
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000589 — Hamburg Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo plates in Text PDF viewed; separate Photos PDF is a not-digitized placeholder)

1871, Craftsman remodelling c.1920, single-story wood frame, rectangular plan sanctuary/vestibule west, vestry east, gable asphalt roof, square hipped tower/belfry near northern slope at west end, weatherboard/novelty/half-timbering, cypress blocks. West front large semicircular leaded stained transom over pair 4/4 sash, double-leaf entry near north wall, five 4/4 windows each N/S side, east two windows + door, Craftsman brackets/knee braces, rafter tails. Photo viewed: white, west gable, arched window, belfry left/north. Photos PDF placeholder; plates in Text viewed.

## Match decision

Chosen GERS `172da090-bab3-444b-b542-a54fd60de7a0` v4, score 37.6, dist 2.4 m,
area 315.7 m², sources Microsoft ML Buildings. score 37.6, dist 2.4m, area 315.7m2, margin 23.6; 25.6x12.7m rectangle fits church plan; identity confident.
Anchor = footprint ring vertex-mean (-91.79470930, 33.22551544), never the NRHP point [-91.79453490599997, 33.225601167000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination (see sculpt.py `massing`).
2. Openings/features: bay rhythm, doors/windows, porch/tower/chimneys per Section 7/photos (`openings`).
3. Refinement: rails, dormers, bands, steps, documented silhouette details (`refine`).

Heights eave 4.4 m / total 7.4 m from story count and photo proportion.
Palette WALL [0.93, 0.91, 0.85, 1] ROOF [0.28, 0.27, 0.26, 1] ACCENT [0.35, 0.45, 0.55, 1] texture wood, from documented materials (B/W photos; colour inferred where nomination silent, flagged).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photo plates were sufficient for form; no signage lettering modelled.

## Judge reviews

# Judge — 91000589 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: square hipped tower/belfry is squat with a truncated pyramid cap and total height in model (9.4 m tower) contradicts README total 7.4 m; Craftsman brackets/rafter tails absent
footprintProblem: none

Rectangular gable church, west semicircular stained transom/pair sash, offset double entry, five windows per side, east windows/door and belfry openings match Section 7/photo; footprint rectangle fits. Weatherboard/half-timbering is only banded, roof overhang obscures side rhythm in render. Regression/detail: five-bay side rhythm regular, belfry silhouette is main detail error, no chimney/dormer/signage documented.
