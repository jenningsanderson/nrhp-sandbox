---
nrhp_ref: '92000083'
nrhp_refs_all:
- '92000083'
name: Dana, Marshall, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Milwaukee
address: 15725 SE. Dana Ave.
gers_id: 241a1bcc-cf5d-4242-bdba-431b73620bc6
status: finished
publishable: true
held_reason: null
lon: -122.6495025923077
lat: 45.40914777692308
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000083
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
source_script: pipeline/manual/92000083.py
model_file: models/oregon/clackamas/models-by-gers/241a1bcc-cf5d-4242-bdba-431b73620bc6.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.6495025923077
  lat: 45.40914777692308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000009ecebaeb91a95ec09bc69ba15db4464099d29fa28fa95ec02939cc3c5eb44640fe24e3bd8fa95ec01d1549055fb44640468f29698fa95ec06409c61c5fb44640c86d45ac8fa95ec0108f691261b44640c290306791a95ec04089cf9d60b44640f114cd5e91a95ec022e6ed6360b44640afee586c93a95ec00aecd6d75fb4464061b0d12893a95ec023aaa6da5db4464008de358d92a95ec0351598045eb446408b77369a92a95ec08ea2186a5eb44640ebde2f0b92a95ec04d0faf905eb446409ecebaeb91a95ec09bc69ba15db44640
  bbox:
  - -122.649623
  - 45.4091074
  - -122.6493781
  - 45.4092124
  index_anchor_offset_m: 1.77
---

# 92000083 — Dana, Marshall, House

15725 SE. Dana Ave., Milwaukee, Clackamas County, Oregon.

Status **finished**. GERS `241a1bcc-cf5d-4242-bdba-431b73620bc6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000083.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000083 — Dana, Marshall, House (Milwaukee)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/92000083-Text.pdf, 92000083-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2.5st English Cottage Arts&Crafts wood shingles, bellcast gable+hip deep eaves, bays, formal entry porch south + north porch, stone/brick; photo obscured by trees, form from text

Model: bespoke `pipeline/manual/92000083.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 148 m2, GERS `241a1bcc-cf5d-4242-bdba-431b73620bc6`).
Eave 5.6 m, total 8.8 m, roof `hip`, floors/opening rows 3,
front azimuth ~169deg. Features written in script: porch, bay, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/92000083.py`; packet `models/oregon/by-gers/241a1bcc-cf5d-4242-bdba-431b73620bc6/model.gltf` +
`metadata.json` (141371 bytes, sha256 9242de80b12b…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92000083-Text.pdf`), nomination photos viewed (`92000083-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: formal entry porch and bellcast eaves were generic; stone entry porch with posts, deep eave band and bay mullions added per Sec7 (photo obscured, form from text). Regenerated bespoke script (no procedural generator), render3 saved: render3.
