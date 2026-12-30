---
nrhp_ref: '99000358'
nrhp_refs_all:
- '99000358'
name: McDougall, Natt and Christena, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3728 Northwest Thurman St.
gers_id: c6aeb493-3126-431a-9d75-1d2255d67b44
status: finished
publishable: true
held_reason: null
lon: -122.7211788
lat: 45.5392813
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000358.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000358.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000358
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
source_script: pipeline/manual/99000358.py
model_file: models/oregon/multnomah/models-by-gers/c6aeb493-3126-431a-9d75-1d2255d67b44.gltf
index: models/oregon/multnomah/index.yaml
---

# 99000358 — McDougall, Natt and Christena, House

3728 Northwest Thurman St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c6aeb493-3126-431a-9d75-1d2255d67b44`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000358.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000358 — McDougall, Natt and Christena, House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1911 Arts-Crafts McDougall residence rock/stucco/half-timber metal roof, sloping Willamette Heights lot basalt walls/terraces, W entrance stair, gabled volumes multi-pane windows; photo shingled/stucco house in trees steep roof

Model: bespoke `pipeline/manual/99000358.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 245 m2, GERS `c6aeb493-3126-431a-9d75-1d2255d67b44`).
Eave 6.2 m, total 9.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
stone chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/99000358.py`; packet `models/oregon/by-gers/c6aeb493-3126-431a-9d75-1d2255d67b44/model.gltf` +
`metadata.json` (139975 bytes, sha256 9142ca3edaa9…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/99000358-Text.pdf), nomination photos viewed (conflation/oregon/cache/99000358-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: stone lower-storey band added, entry porch and gable reduced to photo scale. Regenerated bespoke script (no procedural generator), render3 saved: render3.
