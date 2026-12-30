---
nrhp_ref: '83002177'
nrhp_refs_all:
- '83002177'
name: Whitney and Gray Building and Jake's Famous Crawfish Restaurant
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 401-409 SW 12th Ave.
gers_id: a2d2277a-1f46-4436-93d0-563f580cfffc
status: finished
publishable: true
held_reason: null
lon: -122.68352311818181
lat: 45.522487500000004
eave_height_m: 15.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002177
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
source_script: pipeline/manual/83002177.py
model_file: models/oregon/multnomah/models-by-gers/a2d2277a-1f46-4436-93d0-563f580cfffc.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68352311818181
  lat: 45.522487500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000020000000b0000003f749c36beab5ec0c328081edfc24640104fc0c0bdab5ec029081edfdec246408e03af96bbab5ec0175badb8ddc246408f7c1464baab5ec063e64c24e2c2464044e048a0c1ab5ec0f07a1ffde5c2464008dc0429c2ab5ec085b6f704e4c24640bac8f3cfc2ab5ec09eea909be1c246400356b373bfab5ec0c30e63d2dfc24640e69bc827bfab5ec0f20291eae0c24640991bc2e7bdab5ec0ed174740e0c246403f749c36beab5ec0c328081edfc2464005000000c7ef1241c1ab5ec00fb4a789e3c24640ebb188bcc0ab5ec038d73043e3c246406ebeb623c1ab5ec0451559c6e1c246404afc40a8c1ab5ec01bf2cf0ce2c24640c7ef1241c1ab5ec00fb4a789e3c24640
  bbox:
  - -122.6837654
  - 45.5223914
  - -122.6832514
  - 45.5226437
  index_anchor_offset_m: 6.17
---

# 83002177 — Whitney and Gray Building and Jake's Famous Crawfish Restaurant

401-409 SW 12th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a2d2277a-1f46-4436-93d0-563f580cfffc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002177.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002177 — Whitney and Gray Building and Jake's Famous Crawfish Restaurant (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 4st cream-brick Commercial +1919 rear addition, east 3-bay A-B-A paired 6/1 sash, north 4-bay, galvanized-iron ornament/caps, metal cornice brick parapet, storefront Jake's sign canopy; photos historic + east facade

Model: bespoke `pipeline/manual/83002177.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 548 m2, GERS `a2d2277a-1f46-4436-93d0-563f580cfffc`).
Eave 15.0 m, total 16.0 m, roof `flat`.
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


Files: script `pipeline/manual/83002177.py`; packet `models/oregon/by-gers/a2d2277a-1f46-4436-93d0-563f580cfffc/model.gltf` +
`metadata.json` (465107 bytes, sha256 e48086bc9dad3c39…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/83002177.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
