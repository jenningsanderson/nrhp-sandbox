---
nrhp_ref: '70000016'
name: Whitehall
state: rhode-island
county: Newport
city: Middletown
address: Berkeley Ave.
gers_id: 1cd1c80f-e039-4fd7-8882-c9b8e5643c4a
overture_version: 1
status: finished
lon: -71.2711095
lat: 41.514225
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000016
sculpt: sculpt.py
anchor:
  lon: -71.2711095
  lat: 41.514225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000b4cc22145bd151c0e88b18d1d1c14440d75dea315bd151c0958dbdcdd1c144408448861c5bd151c0668522ddcfc14440b44588e159d151c0547655fbcfc1444073b8567b58d151c02a25ba1dd0c14440c7cdba9058d151c0eeec2b0fd2c14440d921a3a858d151c02faea70cd2c14440d938acba58d151c05e5a1eb5d3c14440c65455c359d151c058271d9bd3c144406d510bca59d151c0b715b13ed4c1444025404d2d5bd151c07626231dd4c14440b4cc22145bd151c0e88b18d1d1c14440
  bbox:
  - -71.2711911
  - 41.514156
  - -71.2710255
  - 41.5142897
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 783ccb3d-2719-4799-9c8f-a91d703a1657
  judge_agent: 6d30f998-e2da-467f-b2d9-0ae56d16aea7
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000016 — Whitehall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone exit 0 and hash-equal 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: timber and clapboard, 'two storeys in height, topped by a hipped and ridged roof', central chimney plan, pedimented doorway 'centred between two of its four first-floor windows', shed-roofed rear lean-to/kitchen ell. Photos: dark clapboard front, 4 first-floor windows, pediment door, hip roof, central chimney, long rear lean-to in pre-restoration west view.

## Match decision

REASSIGNED: top candidate score 25.9 dist 14.1 m area 38.4 m2 is shed-scale, rejected; chosen named 'Whitehall Museum House' candidate score 14.5 dist 44.0 m area 170.3 m2, 13.8x14.8 m main+lean-to plan converges with nomination; provisional reassignment flagged.
Chosen GERS 1cd1c80f-e039-4fd7-8882-c9b8e5643c4a (Overture version 1, release 2026-12-16.0),
score 14.5, dist 44.0 m, area 170.3 m2,
evidence ["name-sim 0.58 'Whitehall Museum House'"], Overture name 'Whitehall Museum House'.
Anchor = footprint ring vertex-mean (-71.27110945, 41.51422497), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor on every
   material, panelized walls/roofs, opening planes proud of walls.
Heights: eave 6.2 m, total 8.8 m — 2-story timber/clapboard, hipped roof + lean-to; no Overture height on named footprint.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks. Held, publishable false, awaiting independent judge.

## Judge reviews

# JUDGE — 70000016 Whitehall (Newport tranche N3, independent judge)

Final scores: 3.5/3/3.5/4/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Front rendered symmetric 5-bay with centred door; photo/nomination show door offset between two of four first-floor windows. Lean-to roof has a diagonal shard plane at the side.
footprintProblem: none

Scores are Massing/Openings/Features/Materials/Footprint-fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Method: candidate hash verified = rounds/stage-3.gltf; README match/evidence and nomination Section 7 + photos in cache-newport-3 read; own z-buffer renders at az 0/90/180/270 + iso 35/215 (cache-newport-3/judge-renders/70000016-z.jpg) compared with nomination photos. Judge did not sculpt this model.

Identity provisional reassignment, accepted: shed-scale nearest (38.4 m2) rightly rejected; chosen named 'Whitehall Museum House' footprint 44 m away, 170.3 m2, 13.8x14.8 m main+lean-to plan converges with nomination. Name+plan+size convergence outweighs NRHP-point distance; anchor remains unverified. Candidate hash = rounds/stage-3.gltf (md5 1d75b3a1...).
Massing/roof 3.5: 2-storey main block, hipped-and-ridged roof, central chimney, long shed-roofed rear lean-to with its own chimney — all documented elements present; lean-to side roof plane shards diagonally.
Openings/bays 3: regular windows all elevations; front symmetry/centred door contradicts documented offset door and 4 first-floor windows.
Features 3.5: pedimented doorway, modillion cornice band, lean-to; wide divided/false half-door not shown.
Materials 4: dark Spanish-brown clapboard with pale trim matches nomination restoration colour.
Footprint fit 3.5: model fills named footprint plan; reassignment flagged provisional in README.
Passes at the bar; offset door is the first fix if iterated.
