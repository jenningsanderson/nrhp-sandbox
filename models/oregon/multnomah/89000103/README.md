---
nrhp_ref: '89000103'
nrhp_refs_all:
- '89000103'
name: Sensel, Henry, Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3556--62 SE Hawthorne
gers_id: a5747669-5a54-4487-a3c4-5b4857d1c15e
status: held
publishable: false
held_reason: Footprint 74m2 7x11m is narrower than 33ft lot/frontage and photo two-bay commercial front;
  partial footprint needs rematch
lon: -122.627372
lat: 45.511915
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000103
quality:
  verdict: held
  held_reason: Footprint 74m2 7x11m is narrower than 33ft lot/frontage and photo two-bay commercial front;
    partial footprint needs rematch
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/89000103.py
model_file: models/oregon/multnomah/models-by-gers/a5747669-5a54-4487-a3c4-5b4857d1c15e.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000103 — Sensel, Henry, Building

3556--62 SE Hawthorne, Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 74m2 7x11m is narrower than 33ft lot/frontage and photo two-bay commercial front; partial footprint needs rematch. GERS `a5747669-5a54-4487-a3c4-5b4857d1c15e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000103.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 74m2 7x11m is narrower than 33ft lot/frontage and photo two-bay commercial front; partial footprint needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000103 — Sensel, Henry, Building (Portland)**

Verdict: Held for rematch
Held reason: Footprint 74m2 7x11m is narrower than 33ft lot/frontage and photo two-bay commercial front; partial footprint needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st wood commercial Sensel building, flat roof parapet broad eaves scroll rafters, shiplap, symmetrical north front display windows transoms, 2 polygonal 2nd bays; photo north/west

Model: bespoke `pipeline/manual/89000103.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 74 m2, GERS `a5747669-5a54-4487-a3c4-5b4857d1c15e`).
Eave 7.4 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
polygonal bays/storefront added; partial held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000103.py`; packet `models/oregon/by-gers/a5747669-5a54-4487-a3c4-5b4857d1c15e/model.gltf` +
`metadata.json` (64660 bytes, sha256 eafc84198d9d…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000103-Text.pdf`), nomination photos viewed (`89000103-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; second polygonal bay added for symmetrical north front, storefront glazing, floating awning removed. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 74m2 7x11m is narrower than 33ft lot/frontage and photo two-bay commercial front; partial footprint needs rematch
