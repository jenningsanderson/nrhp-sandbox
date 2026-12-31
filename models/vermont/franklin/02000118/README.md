---
nrhp_ref: 02000118
name: Swanton School
state: vermont
county: Franklin
city: Swanton
address: 53 Church St.
gers_id: 036f1dd4-2128-4db4-baed-f36f87b3c80a
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix lands: brick
  palette, dense window banks, marble belt course, dormers and five chimneys, windowed pavilions. Remaining:
  hipped slate roof still an oversize slab swallowing the 2.5-story mass, projecting pavilions weak, end
  faces largely blank, quoins/bracketed eaves unreadable. No regression.'
lon: -73.123463075
lat: 44.916296975
eave_height_m: 9.2
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000118
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix lands: brick
    palette, dense window banks, marble belt course, dormers and five chimneys, windowed pavilions. Remaining:
    hipped slate roof still an oversize slab swallowing the 2.5-story mass, projecting pavilions weak,
    end faces largely blank, quoins/bracketed eaves unreadable. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3.5
  - 3
footprint_problem: 'simplified rectangle: pavilions modelled as projections; separate boiler plant not
  modelled'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.123463075
  lat: 44.916296975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a5434c2eeb4752c0e7655e584875464020306a52e54752c0dee3f1594375464033bed474e24752c0c8467b174a75464083312251e84752c06688be164f754640a5434c2eeb4752c0e7655e5848754640
  bbox:
  - -73.1237293
  - 44.9161179
  - -73.1231968
  - 44.9164761
publishable: false
---

# 02000118 — Swanton School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.40); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Colonial Revival 2.5-story symmetrical brick school, hipped slate roof, elevated basement, projecting central pavilions on all facades (Section 7).
- Marble belt course/quoins/name panels, bracketed eaves, hipped dormers, five brick chimneys.
- Dense 2/2 window banks, 15 bays E/W and 13 N/S; north shed porch; photos confirm large hip-roof school.

## Match decision

confident: point-in footprint. Chosen 036f1dd4-2128-4db4-baed-f36f87b3c80a score 90.0, dist 0.0m,
area 879.4m2, Overture height 7.849283218383789, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.123463075, 44.916296975), never the NRHP point [-73.12354098299994, 44.91627636800007].
Footprint problem: simplified rectangle: pavilions modelled as projections; separate boiler plant not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.2m/ridge 13.2m from 2.5 stories + basement; Overture height 7.8m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Hipped slate roof is an oversize slab swallowing the 2.5-story mass; projecting central pavilions are blank boxes, 15/13-bay window banks are partial with blank faces, marble belt/quoins and bracketed eaves are absent, dormers/five chimneys are tiny or floating, and brick renders beige.

Fix applied: shallower hipped slate roof, windowed projecting pavilions, marble belt/quoins, bracketed eaves, dormers, five chimneys, dense banks. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
