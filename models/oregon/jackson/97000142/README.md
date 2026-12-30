---
nrhp_ref: '97000142'
nrhp_refs_all:
- '97000142'
name: Whittle Garage Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 101 Oak St.
gers_id: e1ddb935-180d-4781-88fc-41e59bb681d4
status: finished
publishable: true
held_reason: null
lon: -122.71466505555554
lat: 42.19767621111111
eave_height_m: 4.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000142
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000142.py
model_file: models/oregon/jackson/models-by-gers/e1ddb935-180d-4781-88fc-41e59bb681d4.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71466505555554
  lat: 42.19767621111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000009000000b676ecb1bead5ec072d41bff4f1945401b98816fbfad5ec036a2c5635019454033da4f6bbfad5ec0a97d84ab4d194540bc61365cbfad5ec0c7dee6e84c194540b15d90e3bdad5ec0a955aafa4b194540242b1ac6b8ad5ec0167431bc4819454054b252f7b7ad5ec00f07ae974b19454088b9a46abbad5ec0d22a44d14d194540b676ecb1bead5ec072d41bff4f194540
  bbox:
  - -122.7148093
  - 42.1975322
  - -122.7143534
  - 42.1977658
  index_anchor_offset_m: 6.57
---

# 97000142 — Whittle Garage Building

101 Oak St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `e1ddb935-180d-4781-88fc-41e59bb681d4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000142.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000142 — Whittle Garage Building (Ashland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 1st poured-concrete Western Falsefront garage 42x100ft, east 3-bay facade large bifold freight doors +2 plate windows transom band, 5-part stepped parapet, modified hip roof wood/fiberglass monitor ridge; photos east facade + interior

Model: bespoke `pipeline/manual/97000142.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 413 m2, GERS `e1ddb935-180d-4781-88fc-41e59bb681d4`).
Eave 4.7 m, total 6.4 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.


Files: script `pipeline/manual/97000142.py`; packet `models/oregon/by-gers/e1ddb935-180d-4781-88fc-41e59bb681d4/model.gltf` +
`metadata.json` (85168 bytes, sha256 3aabd3a2af12038f…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: modified-hip roof was a long slab detached from the stepped-parapet facade; rebuilt footprint-following hip, monitor retained.

Regenerated from bespoke `pipeline/manual/97000142.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
