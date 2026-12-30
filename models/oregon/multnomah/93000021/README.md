---
nrhp_ref: '93000021'
nrhp_refs_all:
- '93000021'
name: Hamilton, Alexander B. and Anna Balch, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2723--2729 NW. Savier St.
gers_id: a642bd55-152c-4c07-bd34-667d8854df8c
status: finished
publishable: true
held_reason: null
lon: -122.707485
lat: 45.5348429
eave_height_m: 7.0
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000021
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/93000021.py
model_file: models/oregon/multnomah/models-by-gers/a642bd55-152c-4c07-bd34-667d8854df8c.gltf
index: models/oregon/multnomah/index.yaml
---

# 93000021 — Hamilton, Alexander B. and Anna Balch, House

2723--2729 NW. Savier St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a642bd55-152c-4c07-bd34-667d8854df8c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000021.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000021 — Hamilton, Alexander B. and Anna Balch, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/93000021-Text.pdf, 93000021-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st High Victorian Italianate shiplap, flat roof bracketed cornice, slant bays front/side basement-2nd, encircling porch S/W + balcony; photo bays porch balcony

Model: bespoke `pipeline/manual/93000021.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 180 m2, GERS `a642bd55-152c-4c07-bd34-667d8854df8c`).
Eave 7.0 m, total 7.7 m, roof `flat`, floors/opening rows 3,
front azimuth ~180deg. Features written in script: porch2, bay2, cornice.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: oversized bay glazing removed, slant-bay massing via footprint/porch. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/93000021.py`; packet `models/oregon/by-gers/a642bd55-152c-4c07-bd34-667d8854df8c/model.gltf` +
`metadata.json` (290595 bytes, sha256 4bd3d096b8ab…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/93000021-Text.pdf`), nomination photos viewed (`93000021-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: slant bays front/side (Sec7/photo) were entirely missing; front and side slant bays, encircling porch posts/balcony and bracketed cornice added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
