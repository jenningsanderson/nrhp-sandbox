---
nrhp_ref: 94000384
name: Waihee Church
state: hawaii
county: Maui
city: Waihee
address: Kahekili Hwy.
gers_id: 8b8967e1-3508-406d-aa79-29425f22ee33
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; footprint dims contradict documented size; identity probable
lon: -156.5120176
lat: 20.9319348
eave_height_m: 3.66
total_height_m: 6.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000384
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; footprint dims contradict documented size; identity probable
  sculptor_agent: 783528c8-6ebe-464b-bf66-e7ce6518f276
  judge_agent: 3a374ba9-49ce-4db6-b5e6-71eb0d10c9de
  fix_agent: 0a4ddeb0-503a-459f-9671-2a52f0e91ab6
  rejudge_agent: 45c6a495-bbef-43a2-8c81-81f60486bd10
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.5120176
  lat: 20.9319348
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000081d1e5cd619063c0684293c492ee3440da756f45629063c06a2fa2ed98ee34405663096b639063c055a3570394ee344009e066f1629063c0f3ad0feb8dee344081d1e5cd619063c0684293c492ee3440
  bbox:
  - -156.512136
  - 20.931853
  - -156.511939
  - 20.932021
publishable: false
---

# 94000384 - Waihee Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7 continuation p.1: stone church begun 1848, completed 1858; measures 66 x 30 ft, 12 ft high; lava block in coral-lime mortar, plastered inside and out; horizontal wood siding in transitional gable area; wood-framed roof, asphalt shingles (originally wood); front single door; side elevations four windows + double wood doors, two windows either side of doors, regularly spaced; rear two windows; 6/6 double-hung sash (replaced 1988); original 3-stage wood bell tower + steeple over chancel end removed 1987.
- Photo 1 of 3 (July 1983, side view): long plastered nave, dark shingle roof, side windows/door, 3-stage tower still standing (pre-removal).

## Match decision

Nearest candidate `8b8967e1` (17.5 m, 199.7 m2, 16.4 x 12.1 m) accepted with flag: area close to documented 184 m2 but shorter and wider than 66 x 30 ft. Alternatives rejected: `79c0b2ac` (21.1 m, 133 m2), `ec61fc56` (24.5 m, 146 m2), `6fafe65c` (35.1 m, 248 m2 - length matches but area/distance worse). Modelled at documented 20.1 x 9.1 m, extending past footprint ends; held. Anchor unverified.

## Stages

1. Massing: 20.1 x 9.1 m plastered lava-block nave, asphalt-shingle gable; no tower (removed 1987, despite 1983 photo).
2. Openings/features: front single door + steps, four windows + central double doors per side, two rear windows, 6/6 sash rhythm.
3. Materials/refinement: wood-siding gable panels, eave band, lava-block plinth. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

White plaster over lava block, dark asphalt shingles, cream wood-siding gables, dark sash. Walls 3.66 m (documented 12 ft), ridge 6.9 m.

## Gaps

- Identity among the row of similar footprints along Kahekili Hwy is probable, not certain; footprint dimensions contradict documented 66 x 30 ft.
- Removed bell tower deliberately omitted; if judge prefers 1983-photo state, tower can be restored in a fix round.

## Stage 5 fix round (judge HELD 3.50, footprint-only)

Minor geometry polish only, per judge: ridge lowered 6.9->6.45 m (less
steep vs photo), white plaster colour now renders, sash windows widened
so muntins read, wood-siding gable transition enlarged, dark lava-block
plinth, panelized planes (no diagonal clip across side windows).
Tower removed 1987 still omitted. Candidate = stage 5
(`rounds/stage-5.gltf`), render re-viewed. Held flag kept exactly:
footprint dimensions contradict documented 66x30 ft, identity probable
not certain, anchor unverified; no GERS/match change.

## Judge reviews

# Judge review — 94000384 Waihee Church

Final scores: 4.0/4.0/3.5/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Footprint contradicts documented plan: 16.4x12.1 m polygon vs modelled 20.1x9.1 m (66x30 ft) extending past its ends; identity probable not certain.

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (/5, 0.5 steps). Pass bar: mean>=3.5, none<3, footprint>=3.

Independent judge (did not sculpt). Read README/sculpt.py, viewed render.png, Section 7 continuation and photos (1983 photo pre-dates tower removal).
- Massing/roof 4.0: documented 66x30 ft, 12 ft walls, simple gable correctly modelled; ridge 6.9 m is somewhat steep vs photo.
- Openings/bays 4.0: front single door, four windows + central double doors/side regularly spaced, two rear windows, exactly as Section 7; render diagonal shading clips one side window into a triangular shape.
- Features 3.5: wood-siding gable transition, eave band, lava-block plinth present but faint. Omitting the 3-stage tower is correct for post-1987 state per Section 7, despite 1983 photo showing it — not penalised as missing, but README/judge note must keep that state explicit.
- Materials/color 3.5: dark asphalt shingles correct; plastered walls render tan rather than white, 6/6 sash muntins not legible.
- Footprint fit 2.5: nearest footprint area matches but dimensions do not; model overhangs footprint ends, alternatives rejected on distance/area, anchor unverified. Below pass bar regardless of mean.
Regression/detail: regular openings preserved, no invented ornament. Fix requires footprint/identity verification, not more geometry.

## Re-judge (independent, stage-5 fix)

Re-judge scores: 4.0/4.0/3.5/4.0/2.5 = 3.60
Verdict: HELD
Largest discrepancy: Footprint contradicts documented plan: 16.4x12.1 m polygon vs modelled 66x30 ft (20.1x9.1 m) extending past its ends; identity probable not certain, anchor unverified.

Independent re-judge (did not sculpt). Read JUDGE.md/README/sculpt.py, viewed render.png, nomination cache text/photos. Massing 4.0: documented long nave, 12 ft walls and lowered ridge (6.45 m) correct; tower removed 1987 correctly omitted despite 1983 photo. Openings 4.0: four windows + central double doors per side, front/rear openings as Section 7, no diagonal clip now. Features 3.5: enlarged wood-siding gable transition, eave band and dark lava-block plinth present but faint. Materials 4.0: white plaster now renders against dark asphalt shingles and dark plinth. Footprint 2.5: unchanged dimension contradiction above.
Regression check: no regression; ridge, plaster colour, sash width and panelization fixes verified, regular openings preserved, no invented ornament/tower. HELD on footprint (<3) alone despite mean>=3.5.
