---
nrhp_ref: 02000419
name: Wigwam Village
state: arizona
county: navajo
city: Holbrook
address: 811 W. Hopi Dr.
gers_id: 87a8a44c-8055-42cb-9b3b-b678116d04bf
overture_version: 1
status: held
held_reason: 'identity assumptive: 18-unit Wigwam complex, nearest identical teepee
  modelled as representative unit'
lon: -110.16890945
lat: 34.90219068
eave_height_m: 0.3
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000419
sculpt: sculpt.py
anchor:
  lon: -110.16890945
  lat: 34.90219068
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008a2df30cd08a5bc01a0f5b1f7b7341409032e202d08a5bc056139f967a734140d7ca3ad2cf8a5bc06ecb36267a734140ba105086cf8a5bc092e9d0e97973414025de4b2bcf8a5bc0b6638ff5797341406743a3e0ce8a5bc02d38cd4c7a734140671591bcce8a5bc086f35fd67a734140eaae91c9ce8a5bc06e69da6a7b734140d2b1de03cf8a5bc0a9af9dde7b734140e966da59cf8a5bc08b96f2107c734140787de6accf8a5bc08563f1f67b734140077de9edcf8a5bc00e8fb39f7b7341408a2df30cd08a5bc01a0f5b1f7b734140
  bbox:
  - -110.1689484
  - 34.902158
  - -110.1688682
  - 34.9022237
publishable: false
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity assumptive: 18-unit Wigwam complex, nearest identical teepee
    modelled as representative unit'
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000419 — Wigwam Village #6

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

15 identical teepee units, cone 21ft wide at base, 28ft to top of yellow 2ft tip, 16 triangular sides, wood frame/chicken-wire/stucco, recessed windows, doorway tongue; office+smaller wigwams and other units in complex not modelled. Photo 1 viewed.

## Match decision

Chosen GERS `87a8a44c-8055-42cb-9b3b-b678116d04bf` v1, score 35.0, dist 5.0 m,
area 40.6 m², sources OpenStreetMap. score35.0 dist5.0m area40.6; identical neighbouring teepees (score33) so unit identity within complex is assumptive; one representative unit modelled, complex flagged.
Anchor = footprint ring vertex-mean (-110.16890945, 34.90219068), never the NRHP point
(-110.16894240599999, 34.90226355800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.4×7.3 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): door/windows moved onto cone-surface chord segments at their mid-height radius, doorway tongue/zigzag trim added on the cone, mushroom tip replaced by a slim yellow pipe (r=0.17 m) to 8.5 m. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 0.3 m / total 8.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 02000419 Wigwam Village #6

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/2/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: door and window panels float off the cone surface as flat rectangles instead of recessed openings in the teepee wall
footprintProblem: complex

## Critique
Cone massing is right: 16 segments, ~21 ft base, ~28 ft total with yellow tip, white stucco. But the render shows door/windows detached at the cone base (placed on the rectangular frame segments, not on the sloped cone), the tip reads as a mushroom cap rather than a 2 ft yellow pipe, and the doorway tongue/zigzag trim are absent. Only one representative unit of the 15-unit complex is modelled, identity within the complex assumptive.

## Regression / detail check
Window regularity n/a (single openings); silhouette cone+tip correct in outline, tip form wrong; no signage/chimney/dormer expected.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: only one representative teepee of the 15/18-unit complex is modelled, so complex identity remains assumptive; door panel still flat/yellow-heavy on the cone
footprintProblem: complex

### Critique
Cone, slim yellow tip pipe, doorway tongue/zigzag and on-cone door/window now read against Photo 1; detached panels and mushroom tip fixed.

### Regression / detail check
No regression vs stage-3; window/door regularity appropriate to single unit, silhouette tip is a pipe not a cap, no signage/chimney expected.
