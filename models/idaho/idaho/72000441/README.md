---
nrhp_ref: '72000441'
name: Burgdorf
state: idaho
county: idaho
city: Warrens
address: About 15 mi. W of Warrens
gers_id: a6679bf2-0a43-40fd-8045-2c4e4066f1ee
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.9133829
lat: 45.27693233333333
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000441.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000441.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000441
sculpt: sculpt.py
anchor:
  lon: -115.9133829
  lat: 45.27693233333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000084c76dea72fa5cc04d7dc5bf74a3464023cd696075fa5cc006eba46373a34640e298c00875fa5cc0724573ae72a34640db17d00b77fa5cc0dee7f86871a346404ceabaa676fa5cc08b1de8fc6fa34640f5262b2b72fa5cc03ceaf9e472a3464084c76dea72fa5cc04d7dc5bf74a34640
  bbox:
  - -115.913516
  - 45.2768551
  - -115.9132183
  - 45.2770004
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000441 — Burgdorf

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf` (judge fix,
= candidate). No stage-4 (judge gate). Status held: below pass bar,
awaiting independent re-judge.

## Evidence (Section 7 read; Photos viewed)

Section 7 + Photos viewed: Burgdorf hot-springs resort, log buildings from 1851, main two-story lodge 20+ rooms with large fireplace, bath house, two log-enclosed pools, separate log resort cabins scattered around site. Photo 1 looking NE shows two-story log lodge with gable roof and front porch; photo 2 cabins/pool buildings.

## Match decision

Chosen GERS a6679bf2-0a43-40fd-8045-2c4e4066f1ee v2, score 39.6, dist 30.4 m, area 148.5 m2, Overture 2026-12-16.0. REJECTED top candidate 42659273 (48 m2, 5.8x8.9 m cabin, score 54.2) and f49bd6b0 (51 m2 cabin) as wrong-building for the main lodge; chose a6679bf2 score 39.6 (>=34), 148 m2, polygon-overlap 1.00, size converging with 20-room two-story lodge. Complex is one-of-several: cabins, bath house and pools not modelled.
Anchor = footprint ring vertex-mean (-115.9133829, 45.27693233333333), never the NRHP point
(-115.91291040711378, 45.27711561690642).
Footprint problem: one-of-several.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 5.4 m / total 8.0 m from nomination form,
documented dimensions and photo proportion.
Wall [0.37, 0.27, 0.18, 1], roof [0.29, 0.25, 0.21, 1], accent [0.08, 0.1, 0.12, 1], texture clapboard.
Gaps: Which surviving footprint is the lodge is inferred by size only; lodge window count from photo proportion, plain sash; Mapillary not used.

## Judge reviews

Independent judge (did not sculpt): scores massing/openings/features/
materials/footprint 3/3/3/3/2 = 2.80, verdict HELD (pass bar mean >= 3.5, none < 3,
footprint >= 3). Largest discrepancy: Lodge identity inferred by size only; chosen footprint is a wrong-shape merged outline vs the 16x10 m rectangle modelled, invented chimney and side/back window counts, generic porch, light trim weakening log identity.
footprintProblem: one-of-several

## Stage 5 fix (2026-12-31)

Rotated frame to footprint principal axis (ANG 15) and shifted/shrunk lodge inside outline extents; removed invented chimney; cut side/back openings to photo-supported counts; dark log-course bands and corner log ends, thick log porch posts and rail, porch deck/band in dark wood instead of light trim. Identity/footprint remain inferred - held.
Regression check: documented opening counts/bay rhythm retained, plain
sash/arch openings (no X/star), no lettering/statue, all added geometry
grounded/seated, wall baseColorFactor documented colour (not beige).
Awaiting independent re-judge; no new scores claimed.

## Stage 6 fix (2026-12-31, after HELD stage-5 judge 4/3/3/3/3 = 3.20)

Regular two-floor sash fenestration added to both gable ends and rear elevation at the front bay rhythm; porch roof made one continuous plane with continuous beam tying log posts (no segmented awnings); log/roof palette separated. One-of-several: cabins, bath house and pools remain unmodelled.
footprintProblem: one-of-several. Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Stage 7 targeted fix (2026-12-31, after independent re-judge)

Invented rear fenestration removed entirely (rear and west gable end: no openings -- not documented/photo-visible; log courses only). Photo-visible gable end now fenestrated as in nomination photo 1: 3 lower + 3 upper sash + peak window (previously sunk by E/W inward offset). Front rebuilt as two-story gallery porch per photo 1: lower deck, upper gallery deck/rails/posts and gallery roof. Proud openings, dark glazing, panelized walls. Render-verified 4 azimuths z-buffered: gable-end windows and gallery visible, rear blank of invented windows. One-of-several: cabins/bath house/pools unmodelled; lodge identity still inferred by size. footprintProblem: one-of-several.
Candidate equals `rounds/stage-7.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.
