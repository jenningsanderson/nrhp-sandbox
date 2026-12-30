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
lon: -122.70749300952382
lat: 45.534818071428575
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
anchor:
  lon: -122.70749300952382
  lat: 45.534818071428575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000fa916cbf46ad5ec00d384bc972c4464059b1aec046ad5ec08953f71274c44640d6bb896b46ad5ec05354a29174c44640f419506f46ad5ec0e827e66a75c44640a08e22c646ad5ec094b3c1d375c44640478bd8cc46ad5ec0f95e8dfd76c446404d48105347ad5ec05262d7f676c446400b87945547ad5ec0450a0a2879c446401ca732d648ad5ec0879d730179c44640ab4a11cf48ad5ec05e10919a76c446405e995c3148ad5ec0c34bcba376c44640e11b542c48ad5ec0478c43a275c446407bc674d748ad5ec0a08f8d9b75c446403aeeefc748ad5ec08f58e60874c44640cf23905c48ad5ec07716180d74c44640b7cab84e48ad5ec0d17bbec172c4464064fd0ba947ad5ec096bf31ba72c446404d8d2b8947ad5ec06ce45f7072c446401763601d47ad5ec001a4367172c446405ffbb8ec46ad5ec04ef9c6c672c44640fa916cbf46ad5ec00d384bc972c44640
  bbox:
  - -122.7075709
  - 45.5347424
  - -122.7074231
  - 45.5349474
  index_anchor_offset_m: 2.81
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
