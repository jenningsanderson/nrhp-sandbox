---
nrhp_ref: 02000948
nrhp_refs_all:
- 02000948
name: Tannler--Armstrong House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4420 NE Alameda
gers_id: f7b5521e-ace8-4ed9-9ad3-d99eee3c964b
status: finished
publishable: true
held_reason: null
lon: -122.61811855294116
lat: 45.54336065882353
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000948.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000948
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
source_script: pipeline/manual/02000948.py
model_file: models/oregon/multnomah/models-by-gers/f7b5521e-ace8-4ed9-9ad3-d99eee3c964b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.61811855294116
  lat: 45.54336065882353
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001100000093437a408fa75ec010ad156d8ec5464004b7a4598fa75ec046c0d7c68ec54640aa549ade8fa75ec070e360808ec5464039e16fc58fa75ec06a543b1e8ec54640f2bb445090a75ec09477c4d78dc54640ec713a2490a75ec0f9cca32c8dc54640033e3f8c90a75ec059a7caf78cc54640510c35af8fa75ec0d1a11d8189c546403a4030478fa75ec072c7f6b589c546405da3e5408fa75ec09613a39d89c546402865adfc8da75ec00d44053d8ac54640820937748ea75ec08f1ce90c8cc54640348694fa8da75ec0957dfc4a8cc54640588a89728ea75ec0e7d143238ec5464004ff5bc98ea75ec01728cef68dc5464040e9faf48ea75ec010db27918ec5464093437a408fa75ec010ad156d8ec54640
  bbox:
  - -122.6181975
  - 45.5432588
  - -122.6180407
  - 45.5434197
  index_anchor_offset_m: 2.27
---

# 02000948 — Tannler--Armstrong House

4420 NE Alameda, Portland, Multnomah County, Oregon.

Status **finished**. GERS `f7b5521e-ace8-4ed9-9ad3-d99eee3c964b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000948.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Rolled thatch eaves/ridges approximated straight gable
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000948 — Tannler--Armstrong House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/02000948-Text.pdf`, `02000948-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: English Cottage 1924 stucco over hollow clay tile, rolling mock-thatched roof intersecting gables eyebrow dormers, 2st two intersecting volumes projecting front-end-gable volume off centre, arched doorways decorative brick, narrow paired small-pane windows, red brick belt course, daylight basement west (front east); photos white stucco front gable arched brick entry balcony eyebrow dormer

Model: bespoke `pipeline/manual/02000948.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 143 m2, GERS `f7b5521e-ace8-4ed9-9ad3-d99eee3c964b`).
Eave 6.4 m, total 9.2 m, roof `gable_perp`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: dormer1, balcony, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Rolled thatch eaves/ridges approximated straight gable. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/02000948.py`; packet `models/oregon/by-gers/f7b5521e-ace8-4ed9-9ad3-d99eee3c964b/model.gltf` +
`metadata.json` (94070 bytes, sha256 074d14465f1c…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/02000948-Text.pdf`), nomination photos viewed (`02000948-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: red brick belt course is at foundation/first-story division (Sec7), not mid-wall trim; brick belt and eyebrow dormer added, balconies reduced to entry balcony. Regenerated bespoke script (no procedural generator), render3 saved: render3.
