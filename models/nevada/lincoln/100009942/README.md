---
nrhp_ref: 100009942
name: Gem Theater
state: nevada
county: Lincoln
city: Pioche
address: 648 Main Street
gers_id: db3e835e-f8a0-4f8a-bb00-4de318e63d1f
overture_version: 2
status: finished
held_reason: null
lon: -114.45100763999999
lat: 37.93001956
eave_height_m: 7.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009942.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009942.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009942
sculpt: sculpt.py
anchor:
  lon: -114.45100763999999
  lat: 37.93001956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ab8779a0df9c5cc03a5739590ff74240bd7905fde09c5cc0234fed670cf74240b30ea210dc9c5cc0802260be06f74240a21c16b4da9c5cc02bea82b009f7424007e28629db9c5cc0c56691370af74240ab8779a0df9c5cc03a5739590ff74240
  bbox:
  - -114.4512322
  - 37.9298933
  - -114.4508486
  - 37.9301559
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009942 — Gem Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1937 Art Deco, 2-story reinforced concrete block/stucco, ~100x35 ft (30.5x10.7 m), rectangular NW-SE, flat low-slope roof, tall false-front parapet ~8 ft above roofline on west facade, stepped parapet east, recessed box office/entrances centre front, triangular steel/neon marquee across front with GEM letters + message boards (restored 2022, blue), small window centred above marquee, lower stucco/upper painted block. Substitute nomination text + Thompson Photo 1 (white facade, marquee) viewed; Mapillary: no panoramas within 250 m.

Heights: Eave 7.8/parapet 9.6 m: 2-story + 8 ft false-front parapet per substitute nomination.

## Match decision

cand0 score 115 point-in-footprint + name exact, 403.7 m2, 32.7x12.4 m uv; u=-36deg toward rear SE, front -u (NW), north/Thompson side +v. Adjacent Thompson footprint shares edge - no duplicate GERS.
Chosen candidate index 0: score 115.0, dist 0.0 m, area 403.7 m2,
name 'Gem Theater', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Gem Theater'"]. Anchor = footprint ring vertex-mean
(-114.45100763999999, 37.93001956), never the NRHP point [-114.45109184999995, 37.93005427400004].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.

## Judge reviews

# Judge — 100009942 Gem Theater

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7 (substitute nomination; NPS text/photos not digitized), nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 4/3.5/3.5/3.5/4.5
Final scores: 4/3.5/3.5/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: Marquee lacks GEM lettering/message boards; small centred window above marquee not legible (substitute nomination + adjacent-building photo only)
footprintProblem: none

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy.
