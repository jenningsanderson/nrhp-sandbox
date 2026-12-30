---
nrhp_ref: 07000759
nrhp_refs_all:
- 07000759
name: Yale Union Laundry Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 800 SE 10th Ave.
gers_id: 72a6eadd-ca28-417d-82be-ace75bffcb87
status: finished
publishable: true
held_reason: null
lon: -122.65539488571429
lat: 45.51684505714286
eave_height_m: 9.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000759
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
source_script: pipeline/manual/07000759.py
model_file: models/oregon/multnomah/models-by-gers/72a6eadd-ca28-417d-82be-ace75bffcb87.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65539488571429
  lat: 45.51684505714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000090d4e70ff2a95ec0da26704628c246406c5a2904f2a95ec064f1513530c2464047eb0324f5a95ec0ca2c8c3e30c24640eefec23cf5a95ec0fc1bb4571fc24640151e34bbeea95ec031a53f451fc24640c724c8adeea95ec0e02b5f3c28c2464090d4e70ff2a95ec0da26704628c24640
  bbox:
  - -122.6555931
  - 45.5165793
  - -122.6551928
  - 45.5170973
  index_anchor_offset_m: 14.13
---

# 07000759 — Yale Union Laundry Building

800 SE 10th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `72a6eadd-ca28-417d-82be-ace75bffcb87`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000759.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07000759 — Yale Union Laundry Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text with embedded photos (Photos PDF not digitized). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st deep-red brick Italian Renaissance laundry +1927/1929 L additions, flat roofs half-story light monitor west, large arched ground windows paired narrow upper, cast-stone Egyptian Revival SW corner pilasters/entablature/parapet; embedded historic photo in Text (Photos PDF not digitized)

Model: bespoke `pipeline/manual/07000759.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 1344 m2, GERS `72a6eadd-ca28-417d-82be-ace75bffcb87`).
Eave 9.4 m, total 10.8 m, roof `flat`.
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


Files: script `pipeline/manual/07000759.py`; packet `models/oregon/by-gers/72a6eadd-ca28-417d-82be-ace75bffcb87/model.gltf` +
`metadata.json` (288864 bytes, sha256 41379c07b75cab5a…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/07000759.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
