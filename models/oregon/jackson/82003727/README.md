---
nrhp_ref: '82003727'
nrhp_refs_all:
- '82003727'
name: Wilkinson-Swem Building
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 217 E. Main St.
gers_id: bed7d04e-f995-4f21-bbad-b3f181c085cd
status: finished
publishable: true
held_reason: null
lon: -122.87194214285715
lat: 42.326914185714294
eave_height_m: 8.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003727
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent
    critical judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/82003727.py
model_file: models/oregon/jackson/models-by-gers/bed7d04e-f995-4f21-bbad-b3f181c085cd.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87194214285715
  lat: 42.326914185714294
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000007000000082d358cccb75ec045decdaed6294540bb78e4b4ccb75ec03930140bd7294540f5faeeb1cfb75ec024377980dd2945401ebc1bb0d0b75ec024f5f983dc2945402c007ca6cdb75ec09e29cf17d6294540d2b71677cdb75ec09395babfd5294540082d358cccb75ec045decdaed6294540
  bbox:
  - -122.8721123
  - 42.3268356
  - -122.8718596
  - 42.3270722
  index_anchor_offset_m: 5.71
---

# 82003727 — Wilkinson-Swem Building

217 E. Main St., Medford, Jackson County, Oregon.

Status **finished**. GERS `bed7d04e-f995-4f21-bbad-b3f181c085cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003727.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Depth 28.1m truncated vs 42.7m text (rear to alley missing)
- Bay simplified

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003727 — Wilkinson-Swem Building (Medford)**

Verdict: Held for rematch
Held reason: Footprint 423m2 bbox28x30m vs nomination 20x140ft (260m2); merges neighbouring Main St buildings, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st commercial Eastlake brick Wilkinson-Swem, 20x140ft, narrow Main St facade, bay window above storefront; historic facade detail photo

Model: bespoke `pipeline/manual/82003727.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 423 m2, GERS `39085149-e838-4fff-9ef9-c8add91a3b1e`).
Eave 8.0 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
upper bay/storefront added; merged held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/82003727.py`; packet `models/oregon/by-gers/39085149-e838-4fff-9ef9-c8add91a3b1e/model.gltf` +
`metadata.json` (140152 bytes, sha256 5880457ddc0a…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/82003727-Text.pdf`), nomination photos viewed (`82003727-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; floating awning removed, oriel bay raised to upper facade above storefront. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 423m2 bbox28x30m vs nomination 20x140ft (260m2); merges neighbouring Main St buildings, needs rematch
