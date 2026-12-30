---
nrhp_ref: '90001598'
nrhp_refs_all:
- '90001598'
name: IOOF--Paris Fair Building
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 315 Oak St.
gers_id: 65597458-d09e-40e8-b656-126bdbf619bf
status: finished
publishable: true
held_reason: null
lon: -121.51411315
lat: 45.708618449999996
eave_height_m: 11.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001598.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001598.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001598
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
source_script: pipeline/manual/90001598.py
model_file: models/oregon/hood_river/models-by-gers/65597458-d09e-40e8-b656-126bdbf619bf.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51411315
  lat: 45.708618449999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000b403ae2be6605ec00a5bfd22b2da464007ebff1ce6605ec09bcea9bfb9da4640898f9955e9605ec0bf4868cbb9da46401245926ae9605ec0f9991f24b0da464049c3842ce6605ec06adf3719b0da4640b403ae2be6605ec00a5bfd22b2da4640
  bbox:
  - -121.5142466
  - 45.7084991
  - -121.514045
  - 45.708795
  index_anchor_offset_m: 6.98
---

# 90001598 — IOOF--Paris Fair Building

315 Oak St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `65597458-d09e-40e8-b656-126bdbf619bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001598.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001598 — IOOF--Paris Fair Building (Hood River)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1906 IOOF-Paris Fair Commercial brick 3st 50x100ft, corbelled cornice frieze recessed panels pilasters, stringcourses, 1/1 sash round-arch heads paired 3rd floor IOOF 1906 panel, storefront plate glass, parapet tar/metal roof brick chimney; photo arched windows parapet

Model: bespoke `pipeline/manual/90001598.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 502 m2, GERS `65597458-d09e-40e8-b656-126bdbf619bf`).
Eave 11.2 m, total 12.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
western roof brick chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/90001598.py`; packet `models/oregon/by-gers/65597458-d09e-40e8-b656-126bdbf619bf/model.gltf` +
`metadata.json` (276833 bytes, sha256 2612540841ea…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/90001598-Text.pdf), nomination photos viewed (conflation/oregon/cache/90001598-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: ground storefronts added to Oak St facade (render2 plain door only). Regenerated bespoke script (no procedural generator), render3 saved: render3.
