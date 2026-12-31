---
nrhp_ref: 437
name: Keanae School
state: hawaii
county: Maui
city: Keanae
address: Hana Highway
gers_id: 25f51132-018f-4ba5-82aa-1c150d7d2d9e
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -156.13890735
lat: 20.8525688
eave_height_m: 4.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000665.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000665.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000665
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1b6508ac-f0b3-4e9c-bf7a-0af04f91191c
  judge_agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d
  fix_agent: afa0264f-cea8-4f9e-9dec-f6ef815800a5
  rejudge_agent: 59c320d9-0290-41da-8594-38fc6daad973
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.13890735
  lat: 20.8525688
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000014fe56fc708463c073bd6da642da34403716b94c728463c0ffd53e7848da3440105d50df728463c09d70653f41da3440ed44ee8e718463c01158946d3bda344014fe56fc708463c073bd6da642da3440
  bbox:
  - -156.1390225
  - 20.8524693
  - -156.1387922
  - 20.8526683
publishable: false
---

# 00000665 - Keanae School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Section 7 read; Photo viewed (school from street, 1994). Quotes: "elevated single story wooden structure with corrugated metal roof"; "main portion...constructed in 1912 and the left hand portion was added at a later date"; "front of the school sits on posts. The crawl space under the building is enclosed by horizontal boards"; "facade is defined by a long lanai, located under the main roof"; "rooms of this portion...two steps below the right hand wing"; "shop room has a bank of five windows"; "gable ends have ventilating louvers under the eaves".

## Match decision

Chosen nearest 25f51132 (31.0 m, 275.6 m2, 19.4 x 14.2 m at -30 deg): only candidate within 100 m; size fits main rooms + lanai + addition merged into one rectangle. 8366eb20 (124.7 m, 41.2 x 12.8 m) rejected - far from NRHP point and too long for the documented two-room-plus-addition school; other candidates 127-270 m away rejected on distance.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, vents/columns/steps, palette.

## Palette / heights

Eave 4.8 m, total 7.2 m (evidence in sculpt.py/README above;
Overture height where available noted in match decision).

## Gaps

Single rectangular footprint merges main + addition; modelled length 19.4 m may compress the addition. Lanai side taken as makai (SW) long side; photo shows mauka window pairs. Board-and-batten vs shingle siding by elevation not distinguishable in palette.

## Stage 5 fix round (judge HELD 3.10)

Addressed largest discrepancy (intersecting twin gables + front
fenestration): one long low gable line, main eave/ridge 4.6/6.0 m and
addition 4.05/5.45 m sharing ridge axis/pitch, meeting at a plain step
with no internal gable triangles; right room now three small makai
windows (second room two), shop door moved to mauka side with five-window
shop bank and lavatory bands re-spaced; gable louvers shrunk under ridge;
lanai posts thinner and stepping with roof; token ridge boxes removed;
wall panelization so end-wall windows are not clipped by facets. Saved
rounds/stage-5.gltf, re-rendered render.png. Front matter left for
coordinator/re-judge.

## Judge reviews

# Independent judge review — 00000665 Keanae School

Judge agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d (independent judge, did not sculpt; Maui tranche A)
Evidence judged: README.md, sculpt.py, render.png, nomination Section 7 and photos from cache where digitized (see per-building notes). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.0/2.5/3.0/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Intersecting twin-gable roof and wrong front fenestration: model overlaps a lower addition gable into the main gable and puts the shop door on the lanai, whereas the photo shows one long low gable roof and Section 7 puts the shop bank of five windows and its door facing mauka (rear).

## Per-category justification

- Massing/roof 3.0/5: Elevated single-storey wood school, long lanai under main roof, lower addition and board-enclosed crawl space are captured. But two overlapping gable roofs create a messy intersecting silhouette; photo shows a single long, low-pitched corrugated gable with the addition continuing the line at lower height at the far end. Roof is too tall/steep.
- Openings/bays 2.5/5: Rear counts are well researched (four pairs mauka, five shop windows, high lavatory bands, four large side windows). Front is wrong in detail: right room should have three small makai windows (model: two small windows plus doors), and the shop door is modelled to the lanai though text says shop door faces mauka. Render end wall shows only 2-3 of four side windows, one clipped by a triangular facet; gable louver is grossly oversized versus photo.
- Features 3.0/5: Lanai posts, deck, steps, crawl-space cap and gable louvers present; louvers too large/low, corrugated seams only token boxes on ridge, lanai posts too evenly spaced/thick.
- Materials/color 3.5/5: Pale wood walls and light corrugated-metal roof match the B/W photo's values. Documented board-and-batten (front/right) vs shingle (rear/left) split is not represented; single clapboard texture throughout.
- Footprint fit 3.5/5: Only candidate within 100 m, size plausible for main+lanai+addition merged in one rectangle; lanai inset is a reasonable interpretation. Merged rectangle compresses the addition and forces the twin-roof compromise. Identity plausible, no competing candidate.

## Regression / detail pass
- Window regularity: checked against text/photo bay rhythms above; invented-regular rear/side fenestration and triangular/bow-tie window and wall-facet artifacts in render.png are defects, not detail.
- Silhouette details: roof form, porch/portico, gables, louvers/vents and steps checked against Section 7/photos above; no statues/finials/signage documented for this building.
- Identity/match: see footprint-fit justification above, including reassignment and Lahaina-fire flags where applicable.
- No sculpt.py/README/index edited by judge; stage-3 candidate judged unchanged.


## Re-judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-judged: JUDGE.md initial scores, README.md incl. stage-5 note, sculpt.py, new render.png; nomination text/photos as cited in initial review (digitized/text-only/not-digitized status unchanged). Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Re-judge scores: 3.5/3.0/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Render still reads as two large overlapping roof slabs with gable triangles poking through, and two end-wall windows are bow-tie/clipped despite panelization.

Massing/roof 3.5: code now one shared ridge axis/pitch with plain step (main 4.6/6.0 m, addition 4.05/5.45 m), lower than stage 3, but delivered render silhouette remains intersecting/messy. Openings 3.0: right room three small makai windows and shop door/bank moved mauka per Section 7, yet end-wall bow-tie artifacts persist. Features 3.0: louvers shrunk under ridge, thinner lanai posts, ridge tokens removed; board-and-batten/shingle split still absent. Materials 3.5: pale wood/light corrugated roof unchanged. Footprint 3.5: unchanged merged rectangle, identity plausible.

Regression check vs stage 3: Partial improvement, no feature regression vs stage 3; roof-step and fenestration fixes are in sculpt.py but render artifacts (overlapping slabs, clipped windows) keep it below bar.
