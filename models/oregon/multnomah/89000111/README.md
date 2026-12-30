---
nrhp_ref: '89000111'
nrhp_refs_all:
- '89000111'
name: Piper, Charles, Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3610--24 SE Hawthorne
gers_id: 4b6072d8-049e-4634-be28-fbdc7539bb57
status: finished
publishable: true
held_reason: null
lon: -122.62652920000001
lat: 45.51189368571429
eave_height_m: 5.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000111
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000111.py
model_file: models/oregon/multnomah/models-by-gers/4b6072d8-049e-4634-be28-fbdc7539bb57.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62652920000001
  lat: 45.51189368571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000005edd0c9219a85ec0e412471e88c146406ab63c201aa85ec079beb04687c14640c9d57e211aa85ec0b1c975ae83c146409335ea211aa85ec046eba86a82c14640c5aeeded16a85ec088ac246882c14640d1cfd4eb16a85ec026d4c21b88c146405edd0c9219a85ec0e412471e88c14640
  bbox:
  - -122.626595
  - 45.5117922
  - -122.626399
  - 45.5119665
  index_anchor_offset_m: 2.66
---

# 89000111 — Piper, Charles, Building

3610--24 SE Hawthorne, Portland, Multnomah County, Oregon.

Status **finished**. GERS `4b6072d8-049e-4634-be28-fbdc7539bb57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000111.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000111 — Piper, Charles, Building (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Piper Building Mission/Spanish Revival 1st rectangular flat roof parapet street elevations stepped to NW corner, combed red brick facades pilasters 4 bays Hawthorne, display windows leaded transoms yellow tile bulkheads, clipped NW corner round-arch recessed entry red-tile hip hood highest parapet; photo corner arch tile hoods

Model: bespoke `pipeline/manual/89000111.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 291 m2, GERS `4b6072d8-049e-4634-be28-fbdc7539bb57`).
Eave 5.2 m, total 6.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
leaded-glass transom band over storefronts; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000111.py`; packet `models/oregon/by-gers/4b6072d8-049e-4634-be28-fbdc7539bb57/model.gltf` +
`metadata.json` (117411 bytes, sha256 faf7a3aeaf7b…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/89000111-Text.pdf), nomination photos viewed (conflation/oregon/cache/89000111-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: NW corner tower reduced to red-tile hip hood scale, corner arch reduced, display storefronts added both street elevations. Regenerated bespoke script (no procedural generator), render3 saved: render3.
