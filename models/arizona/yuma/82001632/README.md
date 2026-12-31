---
nrhp_ref: '82001632'
name: Ewing, Frank, House
state: arizona
county: yuma
city: Yuma
address: 700 2nd Ave.
gers_id: 2c37e7ab-54e5-4a63-85de-ebb229f52d19
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62236387
lat: 32.71444415
eave_height_m: 6.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001632.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001632.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001632
sculpt: sculpt.py
anchor:
  lon: -114.62236387
  lat: 32.71444415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aa8fd14bd6a75cc0fc2eb65a715b4040c9271a5ad3a75cc09cf86a47715b404058cbf852d3a75cc08fe21c75745b40406fd34444d6a75cc0ee186888745b4040aa8fd14bd6a75cc0fc2eb65a715b4040
  bbox:
  - -114.6224546
  - 32.7143945
  - -114.6222732
  - 32.7144938
publishable: false
footprint_problem: too-big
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001632 — Ewing, Frank, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, east elevation)

1920 two-story brick Spanish Colonial Revival, symmetrical rectangular plan about 30 ft wide x 50 ft deep, low-pitched hip roof red mission tiles, boxed cornice paired brackets, plastered walls, paired windows, entry porch semicircular arches, one-story addition southeast corner similar design. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `2c37e7ab-54e5-4a63-85de-ebb229f52d19` v4, score 20.4, dist 19.6 m,
area 180.5 m², sources Microsoft ML Buildings.
Nearest candidate 19.6 m, score 20.4, area 180.5 m2, footprint 17.0x11.0 m vs documented 15.2x9.1 m + SE addition; NW of NRHP point at 7th/2nd corner, front east. Assumptive nearest <=25 m, identity held. Margin vs next candidate score: 3.3.
Anchor = footprint ring vertex-mean (-114.62236387, 32.71444415), never the NRHP point
(-114.62216461199995, 32.71424417900005).

## Model / stages / palette / heights

1. Massing: modelled walls u -8.5..8.5 m (east), v -5.4..5.4 m (north) about the
   anchor, front east; two-story plaster block, red tile low hip, boxed cornice brackets, arched entry porch east, SE one-story addition.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): paired windows modelled as regular narrow pairs on front/north/south, paired cornice brackets doubled, SE addition given segmental-arch openings, unevidenced chimney removed. Assumptive match remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 6.2 m / total 7.6 m: Two story + low hip from sheet/photo; Overture height 5.7 m below eave estimate, not used.
Palette WALL [0.88, 0.83, 0.74, 1], ROOF [0.62, 0.3, 0.22, 1], ACCENT [0.3, 0.28, 0.26, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001632 (independent, az2-2 Yuma)

Scores: 3/2/3/4/3 = 3.0
Verdict: HELD
Largest discrepancy: Assumptive nearest footprint at 19.6 m is oversize (17.0x11.0 m vs about 30x50 ft plus SE addition), so identity/plan remain held.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001632-Text.txt / img/82001632-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001632.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Two-story massing, red mission-tile low hip and arched entry porch are recognisable and palette is strong, but paired windows are sparse/twisted, boxed cornice paired brackets are absent, and SE addition is a plain shed block. Detail: brackets/arch rhythm, no signage issue.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: Assumptive nearest footprint at 19.6 m is oversize (17.0x11.0 m vs about 30x50 ft plus SE addition), so identity/plan remain held.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001632-Text.txt / img/82001632-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Two-story massing, red mission-tile low hip, arched entry porch and plaster palette are recognisable; paired windows are now regular narrow pairs and SE addition has segmental-arch openings. Paired cornice brackets are tiny, openings bowtie, and the addition remains a plain shed block.
Regression check: Unevidenced chimney removed; paired windows/brackets/arches are documented, no invented ornament, but panelization triangulation regresses facade cleanliness vs stage-3.
