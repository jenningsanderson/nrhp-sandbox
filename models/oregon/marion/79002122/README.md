---
nrhp_ref: '79002122'
nrhp_refs_all:
- '79002122'
name: Starkey-McCully Block
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 223-233 Commercial St., NE
gers_id: 4387dc35-bd20-4dcb-be9d-f319702358ac
status: finished
publishable: true
held_reason: null
lon: -123.04015514999999
lat: 44.942036099999996
eave_height_m: 8.8
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002122
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent
    critical judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/79002122.py
model_file: models/oregon/marion/models-by-gers/4387dc35-bd20-4dcb-be9d-f319702358ac.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04015514999999
  lat: 44.942036099999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000060000001da386808dc25ec044801d499378464031f54e6095c25ec0e884d0419778464072ca373696c25ec059541fa397784640f40478c196c25ec04e3c0c529578464052fb63108ec25ec02d5e2c0c917846401da386808dc25ec044801d4993784640
  bbox:
  - -123.0404514
  - 44.9419265
  - -123.0398866
  - 44.9421276
  index_anchor_offset_m: 1.58
---

# 79002122 — Starkey-McCully Block

223-233 Commercial St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `4387dc35-bd20-4dcb-be9d-f319702358ac`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002122.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Depth ~47m oversize rear mass in slices, assumptive

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002122 — Starkey-McCully Block (Salem)**

Verdict: Held for rematch
Held reason: Footprint is a 44m-long narrow strip (365m2) vs remaining block about 70ft frontage with deep plan; partial/merged strip needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st brick Starkey-McCully Block 1867, cast-iron arcade 17 ground bays originally, trabeated 2nd openings, bracketed cornice/parapet, remaining northerly 70ft; historic photo Court St

Model: bespoke `pipeline/manual/79002122.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 365 m2, GERS `4387dc35-bd20-4dcb-be9d-f319702358ac`).
Eave 8.0 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arcade arches and cornice band added; strip held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/79002122.py`; packet `models/oregon/by-gers/4387dc35-bd20-4dcb-be9d-f319702358ac/model.gltf` +
`metadata.json` (144063 bytes, sha256 a27d0729c561…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/79002122-Text.pdf`), nomination photos viewed (`79002122-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; floating awning + oversize arch removed, cast-iron arcade arch + bracketed cornice band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint is a 44m-long narrow strip (365m2) vs remaining block about 70ft frontage with deep plan; partial/merged strip needs rematch
