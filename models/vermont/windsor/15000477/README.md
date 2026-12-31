---
nrhp_ref: '15000477'
name: Fox Stand
state: vermont
county: Windsor
city: Royalton
address: 5615 VT 14
gers_id: 6d6dfb2c-4fd4-4a66-bc9c-bd9ca11c977e
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix verified:
  ell/garage wing shrunk with cleaner junction, semicircular fanlight and keystone over segmental-arch
  door, corner quoins, brick chimneys. Still held: ell roof junction still muddled, fanlight/keystone
  barely legible, stories/bays inferred from footprint.'
lon: -72.5646256875
lat: 43.8234099
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000477.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000477.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000477
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix verified:
    ell/garage wing shrunk with cleaner junction, semicircular fanlight and keystone over segmental-arch
    door, corner quoins, brick chimneys. Still held: ell roof junction still muddled, fanlight/keystone
    barely legible, stories/bays inferred from footprint.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: footprint T-plan includes ell; stories/bays inferred from photos+footprint, flagged
sculpt: sculpt.py
anchor:
  lon: -72.5646256875
  lat: 43.8234099
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000019158266212452c07d40a03369e94540f491efad232452c07dd00e1368e945407da6a844232452c084ad235866e94540e1968fa4242452c02bc47eaa65e9454059576023242452c0d913138a63e94540e240a3cf222452c020c0d83164e9454071885d80222452c0e565a8e562e945407391312d202452c0f612190c64e9454019158266212452c07d40a03369e94540
  bbox:
  - -72.5647365
  - 43.8233306
  - -72.5644639
  - 43.823523
publishable: false
---

# 15000477 — Fox Stand

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Brick tavern (Fox Stand), Flemish-bond east front/common-bond elsewhere, granite rubble foundation (Section 7).
- Segmental-arch door surround with keystone + semicircular fanlight; large brick fireplaces with bread ovens inside.
- Historic tavern/meeting place on VT14; neighbouring former property buildings separate. Photos in Text PDF.

## Match decision

confident (point-in-footprint, score 90; current name Roma's Butchery). Chosen 6d6dfb2c-4fd4-4a66-bc9c-bd9ca11c977e score 90.0, dist 0.0m,
area 274.1m2, Overture height 6.498580455780029, name "Roma's Butchery",
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.5646256875, 43.8234099), never the NRHP point [-72.56458699999996, 43.82341800000006].
Footprint problem: footprint T-plan includes ell; stories/bays inferred from photos+footprint, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.0m from 2 stories; Overture height 6.5m under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.60/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 3, footprint_fit 2.5).
Largest discrepancy: Brick tavern massing and segmental-arch door read, but ell/garage wing is oversized and roof junction muddled, chimneys pale, fanlight/keystone and Flemish-bond distinction not legible; stories/bays inferred.

Stage-5 changes, addressing that discrepancy first: ell/garage wing shrunk with cleaner roof junction, semicircular fanlight and keystone over the segmental-arch door, corner quoins (chimneys now brick). Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
