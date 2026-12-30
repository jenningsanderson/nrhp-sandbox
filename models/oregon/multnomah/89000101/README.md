---
nrhp_ref: '89000101'
nrhp_refs_all:
- '89000101'
name: Wallace, John M., Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3645--55 SE Yamhill
gers_id: 35cd5ed8-0234-4210-a683-92334d6a5117
status: finished
publishable: true
held_reason: null
lon: -122.62608013333335
lat: 45.515910544444445
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000101
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000101.py
model_file: models/oregon/multnomah/models-by-gers/35cd5ed8-0234-4210-a683-92334d6a5117.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62608013333335
  lat: 45.515910544444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000682e26ec11a85ec060b58d9a0ac24640c042418413a85ec01ef4119d0ac2464014419c8713a85ec062516c6006c24640a538a2d60fa85ec0bb54b65906c24640513a47d30fa85ec0015130630ac246400352ac6411a85ec0bf8fb4650ac246409811836511a85ec0664aeb6f09c24640c74d68ed11a85ec0fb09c27009c24640682e26ec11a85ec060b58d9a0ac24640
  bbox:
  - -122.626192
  - 45.5158188
  - -122.6259659
  - 45.5159489
  index_anchor_offset_m: 4.89
---

# 89000101 — Wallace, John M., Fourplex

3645--55 SE Yamhill, Portland, Multnomah County, Oregon.

Status **finished**. GERS `35cd5ed8-0234-4210-a683-92334d6a5117`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000101.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Twin parallel gables simplified single ridge; stepped parapet as crest blocks
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000101 — Wallace, John M., Fourplex (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89000101-Text.pdf`, `89000101-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Craftsman fourplex 2.5st U-plan two parallel gable roofs N-S axis stepped gable parapet ends, variegated shingle cladding, overhanging eaves dentilated cornice mock rafter ends, miniature gable dormers over 2st polygonal bays east/west, south main elevation pair doors centred recess corner porches criss-cross balustrades square columns, 2 red brick chimneys; photos south stepped gables porches bays

Model: bespoke `pipeline/manual/89000101.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 238 m2, GERS `35cd5ed8-0234-4210-a683-92334d6a5117`).
Eave 7.0 m, total 10.4 m, roof `gable_perp`, floors/opening rows 2,
front azimuth ~180deg. Features written in script: porch2, bay, chimney2, crest.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Twin parallel gables simplified single ridge; stepped parapet as crest blocks. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89000101.py`; packet `models/oregon/by-gers/35cd5ed8-0234-4210-a683-92334d6a5117/model.gltf` +
`metadata.json` (134708 bytes, sha256 a3661a9e9021…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000101-Text.pdf`), nomination photos viewed (`89000101-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating iron cresting is not evidenced; stepped gable parapet ends and miniature dormers over east/west bays (Sec7/photo) added, cresting removed. Regenerated bespoke script (no procedural generator), render3 saved: render3.
