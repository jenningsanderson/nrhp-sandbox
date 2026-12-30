---
nrhp_ref: 00000509
nrhp_refs_all:
- 00000509
name: Dutchman Peak Lookout
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: FS Rd. 20 approx. 25 mi. SW of Ashland
gers_id: 068bfe4b-9600-4c9c-aa54-fb6bcd2783c3
status: finished
publishable: true
held_reason: null
lon: -122.8908629
lat: 42.043595100000005
eave_height_m: 3.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000509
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
source_script: pipeline/manual/00000509.py
model_file: models/oregon/jackson/models-by-gers/068bfe4b-9600-4c9c-aa54-fb6bcd2783c3.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.8908629
  lat: 42.043595100000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007bf8325104b95ec0c0531223950545405179854f04b95ec0ead8f797930545406f7ec34403b95ec0a9177c9a9305454099fd704603b95ec013526d26950545407bf8325104b95ec0c053122395054540
  bbox:
  - -122.8908885
  - 42.0435667
  - -122.8908245
  - 42.0436142
  index_anchor_offset_m: 0.74
---

# 00000509 — Dutchman Peak Lookout

FS Rd. 20 approx. 25 mi. SW of Ashland, Ashland, Jackson County, Oregon.

Status **finished**. GERS `068bfe4b-9600-4c9c-aa54-fb6bcd2783c3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000509.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000509 — Dutchman Peak Lookout (Ashland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/00000509-Text.pdf`, `00000509-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1927 D-6 cupola lookout ground cabin 12x12ft hip wood-shingle roof, cupola 6x6ft, window banks each wall, catwalk 3ft rail, clapboard stone foundation; photo cupola catwalk

Model: bespoke `pipeline/manual/00000509.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 28 m2, GERS `068bfe4b-9600-4c9c-aa54-fb6bcd2783c3`).
Eave 3.2 m, total 6.4 m, roof `hip`, floors/opening rows 1.
Features written in script: cupola.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/00000509.py`; packet `models/oregon/by-gers/068bfe4b-9600-4c9c-aa54-fb6bcd2783c3/model.gltf` +
`metadata.json` (37622 bytes, sha256 12379e9cb898…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/00000509-Text.pdf`), nomination photos viewed (`00000509-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: walls filled catwalk outline (5.3m square) instead of 12x12ft cabin, cupola cap read as flat diamond; cabin footprint scaled to 3.7m about centroid so catwalk surrounds it, azimuth to front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
