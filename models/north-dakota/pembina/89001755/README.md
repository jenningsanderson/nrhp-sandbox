---
nrhp_ref: '89001755'
name: US Customs House and Post Office--Pembina
state: north-dakota
county: Pembina
city: Pembina
address: 125 S. Cavalier St.
gers_id: 2deb3442-8b53-4933-be0c-d5b5401cee23
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Split footprint
  unchanged (chosen GERS piece is the main strip; modelled wings sit outside it); wing/end elevations
  blank and porch/dormer detail small.
lon: -97.2444007
lat: 48.966505025000004
eave_height_m: 6.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001755.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001755.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001755
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Split footprint
    unchanged (chosen GERS piece is the main strip; modelled wings sit outside it); wing/end elevations
    blank and porch/dormer detail small.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.2444007
  lat: 48.966505025000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a7cccd37a24f58c0b5368dedb57b4840ab387aa1a54f58c05a6f8a7db87b4840a502dd4da64f58c085f46ff2b67b4840a19630e4a24f58c04afc9b61b47b4840a7cccd37a24f58c0b5368dedb57b4840
  bbox:
  - -97.2445254
  - 48.9664423
  - -97.244276
  - 48.9665677
publishable: false
---

# 89001755 — US Customs House and Post Office--Pembina

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Photos PDF not digitized/placeholder; photos in Text PDF where present, labelled in evidence.

## Evidence + match decision

US Customs House and Post Office, Pembina (Photos PDF HTTP 500, Text only): Colonial Revival deep red wire-faced brick, gambrel slate roof, main 2-story block flanked east/west by gambrel wings, flat 1-story wings south, front porch north, 12/12 double-hung white windows, limestone sills/keystones, front dormers gabled with returned eaves/pilasters/round-arch windows, post office entrance SE on Cavalier St. Overture footprint split into pieces; chosen piece is main front block strip (17.6x6.2m in uv, u NW-SE, front NE -v), wings excluded/flagged.

Chosen GERS `2deb3442-8b53-4933-be0c-d5b5401cee23` v1, score 37.5, 2.5m from
NRHP point, 106.1m2, sources ['OpenStreetMap']. Identity: score 37.5 but footprint split; main block piece chosen, wings in adjacent pieces.
Anchor = footprint ring vertex-mean (-97.2444007, 48.966505025000004), never the NRHP point.
Status: held — split footprint; main gambrel block modelled, flanking/flat wings excluded.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 10.8m. Eave 6.8m 2 stories, gambrel top 10.8m inferred from Section 7 dormers; no Overture height.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): documented flanking gambrel wings and flat one-story south wings added either side of the main block, main gambrel profile made explicit with steep lower slopes, dormers given pilaster surrounds and round-arch windows, limestone sill/keystone piers and water table added; dark glazing behind white 12/12 sash read. Split-footprint trap remains as judged (chosen GERS piece is the main strip; wings modelled in documented positions); regular sash rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
