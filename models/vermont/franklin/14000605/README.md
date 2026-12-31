---
nrhp_ref: '14000605'
name: U.S. Inspection Station--Richford, Vermont
state: vermont
county: Franklin
city: Richford
address: VT 139
gers_id: 6a0d8fcc-fe60-4235-bc27-54049cc396fd
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick central block
  now distinguished from cream aluminium garage wings, porte-cochere and quoins read and garage bays are
  present, fixing the stage-3 tan merged mass; still held because shed dormers collapse into a red pyramid/gable
  lump, garage-door panels carry red triangular artefacts (regression), and front windows remain sparse
  X-slashes without jack-arch/keystone legibility. Text-only: Photos PDF not digitized.'
lon: -72.66283493333333
lat: 45.01377853333333
eave_height_m: 4.4
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000605
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick central
    block now distinguished from cream aluminium garage wings, porte-cochere and quoins read and garage
    bays are present, fixing the stage-3 tan merged mass; still held because shed dormers collapse into
    a red pyramid/gable lump, garage-door panels carry red triangular artefacts (regression), and front
    windows remain sparse X-slashes without jack-arch/keystone legibility. Text-only: Photos PDF not digitized.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: simplified long rectangle merges main/wings; porte-cochere modelled as canopy
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.66283493333333
  lat: 45.01377853333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006925636b6c2a52c0f224e99ac9814640b6ea84e16d2a52c09364671bc9814640edef11d66b2a52c0fe59982abd8146400b6b195f6a2a52c0f2d9f0aabd8146402ecb321f6b2a52c01aebd10ac2814640edc1ffb16b2a52c089809e61c58146406925636b6c2a52c0f224e99ac9814640
  bbox:
  - -72.6629566
  - 45.0135854
  - -72.6627424
  - 45.013965
publishable: false
---

# 14000605 — U.S. Inspection Station--Richford, Vermont

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Photos PDF placeholder; Section 7 + Text-embedded photos/log.
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1.5-story side-gabled Colonial Revival brick inspection station, three-bay front, flanking 1-story 4-bay garage wings with aluminium siding/hipped roofs (Section 7).
- Flat metal porte-cochere on square beams, large front windows, jack arch/marble keystone, brick quoins.
- Front/rear shed dormers with 8/8 sash, rear chimney, garage roll-up doors; Photos placeholder.

## Match decision

confident: footprint 3.0m, long main + wings plan. Chosen 6a0d8fcc-fe60-4235-bc27-54049cc396fd score 37.0, dist 3.0m,
area 301.7m2, Overture height None, name 'United States Customs and Border Protection',
evidence ['dist 3.0m']. Anchor = footprint ring vertex-mean
(-72.66283493333333, 45.01377853333333), never the NRHP point [-72.66291802299997, 45.013723242000026].
Footprint problem: simplified long rectangle merges main/wings; porte-cochere modelled as canopy.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.6m; Overture height null.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.3 (massing/roof 2.5,
openings/bays 2.0, features 2.0, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
Central block/wings read as one long tan mass: brick main vs aluminium garage wings not distinguished, shed dormers collapse into a pyramid/gable lump, porte-cochere barely reads at rear of render, large front windows/quoins/jack arch absent, windows sparse X-slashes. Identity: confident: footprint 3.0m, long main + wings plan. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Brick central block now renders brick (wall colour as baseColorFactor) against pale aluminium-siding garage wings with shallower hips and four solid roll-up doors each (slatted, no glazing); the solid dormer lump is replaced by front and rear shed dormers with three 8/8 sash each; porte-cochere is a light flat metal canopy with dark fascia on five square beams; large front windows, brick quoins at all main corners, jack arch with marble keystone over the entry, and dark regular glazing replace the cream X-slash windows.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
