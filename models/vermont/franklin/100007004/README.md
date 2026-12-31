---
nrhp_ref: '100007004'
name: Ovitt Grist Mill
state: vermont
county: Franklin
city: Enosburgh
address: 1796 Tyler Branch Rd.
gers_id: f8e9a310-4c0f-45d1-81b5-1c58b9202024
status: held
held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; Fix lands: invented
  porch/lean-to removed, stacked mill loading doors in gable, stone foundation. Remaining: evidence-poor
  provisional model only - generic gabled mill block from footprint/height/type with regular invented
  window rhythm; no defensible exterior detail, materials or openings verified (NPS placeholders, substitute
  link 404). No regression.'
lon: -72.79625011515152
lat: 44.87142230909091
eave_height_m: 8.8
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007004.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007004.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007004
quality:
  verdict: HELD
  score: 2.3
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; Fix lands: invented
    porch/lean-to removed, stacked mill loading doors in gable, stone foundation. Remaining: evidence-poor
    provisional model only - generic gabled mill block from footprint/height/type with regular invented
    window rhythm; no defensible exterior detail, materials or openings verified (NPS placeholders, substitute
    link 404). No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2
  - 2
  - 2.5
  - 2.5
footprint_problem: 'evidence-poor substitute: form from footprint/height/mill type only; detail provisional'
materials_note: 'Substitute: NPS listing/address + footprint; ACCD draft link 404 on 2026-12-30.'
sculpt: sculpt.py
anchor:
  lon: -72.79625011515152
  lat: 44.87142230909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000022000000234097baf53252c08b57b494876f4640b3486ea8f33252c043a5b679886f4640ee186888f43252c06b5a73918c6f464024d0059af43252c08e3056e58c6f4640d6eda29ef43252c08e3056e58c6f4640f46272b4f43252c08e3056e58c6f46403b6ef8ddf43252c0057b5dd08c6f4640dc7cc800f53252c0d0c3bfbe8c6f46406b4eb91df53252c0594ba6af8c6f464071afcc5bf53252c0d69a9c908c6f4640e83eef7cf53252c035a3d57f8c6f464005e2d0b6f53252c0713150638c6f46402f8f90dcf53252c012fb04508c6f4640d0b46911f63252c077082d358c6f46405e6f511cf63252c0fa8a24308c6f4640645a9bc6f63252c01876bdd98b6f464040e0dcbaf63252c0f4cdeca98b6f46407c8560b0f63252c04da3247f8b6f46402970fc9af63252c0420f10278b6f464005f63d8ff63252c01e673ff78a6f464046a0b07af63252c08f5033a48a6f4640c306b06df63252c084ea30708a6f464064d0645af63252c048d27f208a6f46404c778d4cf63252c054ae4be8896f46408200193af63252c09613a39d896f4640d5e76a2bf63252c025726660896f46406a90381af63252c04f95ef19896f464094f8dc09f63252c0f63581d8886f464088c0ecf9f53252c09cd61297886f46401d69bae8f53252c0c6f99b50886f4640a6f0a0d9f53252c0ea173614886f4640a6d997c7f53252c02c7d8dc9876f4640171fb0bcf53252c05bd3179d876f4640234097baf53252c08b57b494876f4640
  bbox:
  - -72.796312
  - 44.8713251
  - -72.7961217
  - 44.8714873
publishable: false
---

# 100007004 — Ovitt Grist Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.20); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Substitute sources only: Ovitt Grist Mill, 1796 Tyler Branch Rd, listed 2021; NPS Text/Photos are placeholders and ACCD draft PDF link returned 404.
- Footprint is a tall mill mass 15.7x11.0m with Overture height 15.0m; modelled as multi-story gabled mill block with loading doors/windows.
- No defensible exterior detail beyond mill type/footprint was retrieved; openings are regular mill rhythm and flagged for judge.

## Match decision

defensible: nearest footprint 3.5m at listed address. Chosen f8e9a310-4c0f-45d1-81b5-1c58b9202024 score 36.5, dist 3.5m,
area 167.5m2, Overture height 15.0, name None,
evidence ['dist 3.5m']. Anchor = footprint ring vertex-mean
(-72.79625011515152, 44.87142230909091), never the NRHP point [-72.79633399999994, 44.87140400000004].
Footprint problem: evidence-poor substitute: form from footprint/height/mill type only; detail provisional.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.8m/ridge 13.4m toward Overture height 15.0m; provisional.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Evidence-poor provisional model: generic gabled mill block from footprint/height/type only, with regular invented X-window/loading rhythm and a small porch; no defensible exterior detail, materials or openings could be verified (NPS placeholders, substitute link 404).

Fix applied: evidence-poor provisional: invented porch/lean-to removed, stacked mill loading doors in gable, stone foundation, no unevidenced detail added. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
