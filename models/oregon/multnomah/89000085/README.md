---
nrhp_ref: '89000085'
nrhp_refs_all:
- '89000085'
name: Jones, Clarence H., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1834 SE Ankeny
gers_id: fe71036b-3465-43f6-ae02-2c53166c898e
status: finished
publishable: true
held_reason: null
lon: -122.64671438
lat: 45.52199668
eave_height_m: 4.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000085
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/89000085.py
model_file: models/oregon/multnomah/models-by-gers/fe71036b-3465-43f6-ae02-2c53166c898e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64671438
  lat: 45.52199668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000003db77fb62a95ec0ef82d261cfc24640e57cb1f762a95ec04704e3e0d2c246400e805df264a95ec02fc214e5d2c24640f63d8ff664a95ec0d7400466cfc2464003db77fb62a95ec0ef82d261cfc24640
  bbox:
  - -122.6467873
  - 45.5219538
  - -122.6466655
  - 45.522061
  index_anchor_offset_m: 1.51
---

# 89000085 — Jones, Clarence H., House

1834 SE Ankeny, Portland, Multnomah County, Oregon.

Status **finished**. GERS `fe71036b-3465-43f6-ae02-2c53166c898e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000085.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000085 — Jones, Clarence H., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st Queen Anne cottage, main hip cross jerkinhead dormers, dentil frieze, polygonal bays leaded transoms, north porch, 2 brick chimneys, shingle walls; photo north/west

Model: bespoke `pipeline/manual/89000085.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 112 m2, GERS `fe71036b-3465-43f6-ae02-2c53166c898e`).
Eave 4.8 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
jerkin dormers/bay absent; dormers, bay, porch and chimney added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000085.py`; packet `models/oregon/by-gers/fe71036b-3465-43f6-ae02-2c53166c898e/model.gltf` +
`metadata.json` (93172 bytes, sha256 ee64219e6926…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000085-Text.pdf`), nomination photos viewed (`89000085-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: jerkinhead dormers enlarged, polygonal bay lowered, porch narrowed to north porch. Regenerated bespoke script (no procedural generator), render3 saved: render3.
