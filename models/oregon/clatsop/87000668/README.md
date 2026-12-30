---
nrhp_ref: '87000668'
nrhp_refs_all:
- '87000668'
name: Fisher, Ferdinand, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 687 Twelfth St.
gers_id: 786f8556-425e-4e6b-b0db-a3d809af7305
status: finished
publishable: true
held_reason: null
lon: -123.83063011428571
lat: 46.18639678571429
eave_height_m: 7.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000668.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000668.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000668
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000668.py
model_file: models/oregon/clatsop/models-by-gers/786f8556-425e-4e6b-b0db-a3d809af7305.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.83063011428571
  lat: 46.18639678571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002d28678327f55ec082250d24de174740fcc2d08f2bf55ec0ee934847de174740ba185ea42bf55ec01a53b0c6d917474086c954c128f55ec0a8df85add917474033cbf9bd28f55ec043b8b87cda174740ce1f2e9427f55ec049bda772da1747402d28678327f55ec082250d24de174740
  bbox:
  - -123.8307887
  - 46.1863305
  - -123.8305367
  - 46.1864709
  index_anchor_offset_m: 2.93
---

# 87000668 — Fisher, Ferdinand, House

687 Twelfth St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `786f8556-425e-4e6b-b0db-a3d809af7305`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000668.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000668 — Fisher, Ferdinand, House (Astoria)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/87000668-Text.pdf` / `87000668-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: High Victorian Italianate 2st+attic 45x60ft bevel siding, low hip, west front two slanted 2st bays flanking entry porch, bracketed entablature, 3 brick chimneys; photos W/N.

Model: bespoke `pipeline/manual/87000668.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `786f8556-425e-4e6b-b0db-a3d809af7305` (queue area 276 m2, height 6.902159690856934, floors None, score 75.0). Eave 7.2 m, total 9.8 m, 2 modelled storey(s), roof form `hip`, front compass 180deg. Per-edge opening panels and features (bay2, porch, chim2, band) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/87000668.py`; packet `models/oregon/by-gers/786f8556-425e-4e6b-b0db-a3d809af7305/` (metadata.json + model.gltf only, 114762 bytes, sha256 c800da745a0496b9...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: two slanted two-storey bays flanking entry porch missing; both bays + entry porch added.

Regenerated from bespoke `pipeline/manual/87000668.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
