---
nrhp_ref: '79002132'
nrhp_refs_all:
- '79002132'
name: Railway Exchange Building and Huber's Restaurant
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 320 SW Stark St.
gers_id: f2eb6511-8758-4206-836c-34b66f025f3a
status: finished
publishable: true
held_reason: null
lon: -122.67513237142857
lat: 45.520224614285716
eave_height_m: 21.5
total_height_m: 22.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002132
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
source_script: pipeline/manual/79002132.py
model_file: models/oregon/multnomah/models-by-gers/f2eb6511-8758-4206-836c-34b66f025f3a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67513237142857
  lat: 45.520224614285716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000005495117239ab5ec06e6aa0f99cc246405f268a903aab5ec0a6bd1cd198c246404a6fc9bb34ab5ec0254795bc95c24640329d8ce035ab5ec015a6947c91c2464035fa87e32fab5ec076ba3d528ec24640423b4ca02dab5ec04e08c2ba96c246405495117239ab5ec06e6aa0f99cc24640
  bbox:
  - -122.6754495
  - 45.5199683
  - -122.6746598
  - 45.5204155
  index_anchor_offset_m: 19.61
---

# 79002132 — Railway Exchange Building and Huber's Restaurant

320 SW Stark St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f2eb6511-8758-4206-836c-34b66f025f3a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002132.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002132 — Railway Exchange Building and Huber's Restaurant, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/79002132-Text.pdf` + Photos `conflation/oregon/cache/79002132-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 6st office 1910 L site 200x50+50x100ft, Stark north 13 bays Fourth west 3 Third east 6, galvanized pilasters frieze column-spandrel plate windows arched top floor, storefront awnings; photo long arched-top block

Model: bespoke script `pipeline/manual/79002132.py`, rooted in Overture footprint 1377 m2, GERS `f2eb6511-8758-4206-836c-34b66f025f3a`, front outward azimuth 21 deg, eave 21.5 m, total 22.8 m, 6 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/f2eb6511-8758-4206-836c-34b66f025f3a/` (metadata.json + model.gltf only, 1164439 bytes, sha256 f0fcc4cb57bdec09…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/79002132-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: crests + duplicated awning on L block; arches only top floor in Sec7. Removed crests/duplicate awning, added pilaster strips + frieze band. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/f2eb6511-8758-4206-836c-34b66f025f3a/` metadata.json + model.gltf only (1159537 bytes, sha256 8b6a38966239…). No manifest/sculpt-progress updated, no publishing.
