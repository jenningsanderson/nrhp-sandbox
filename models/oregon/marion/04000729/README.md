---
nrhp_ref: 04000729
nrhp_refs_all:
- 04000729
name: Delaney--Edwards House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 4292 Delaney Rd. SE
gers_id: 218c29b3-2d8a-4088-8a92-ef89780bfa53
status: finished
publishable: true
held_reason: null
lon: -122.97235597272729
lat: 44.843077936363635
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000729.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000729.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000729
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
source_script: pipeline/manual/04000729.py
model_file: models/oregon/marion/models-by-gers/218c29b3-2d8a-4088-8a92-ef89780bfa53.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.97235597272729
  lat: 44.843077936363635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000656df8823bbe5ec0f7d676c9ee6b4640eda98bca3cbe5ec080a6142aee6b464076c1e09a3bbe5ec029594e42e96b464017e41d963cbe5ec04716d5c7e86b4640acbd99e23bbe5ec0c0c870e1e56b46409581035a3abe5ec04e69b3a0e66b46402f8be4863abe5ec0cbcc165ae76b464084bd892139be5ec024b6bb07e86b464054da2ca839be5ec02fa0bc34ea6b4640ee844d533abe5ec0a089b0e1e96b4640656df8823bbe5ec0f7d676c9ee6b4640
  bbox:
  - -122.9724604
  - 44.8429529
  - -122.972237
  - 44.8432247
  index_anchor_offset_m: 7.85
---

# 04000729 — Delaney--Edwards House

4292 Delaney Rd. SE, Salem, Marion County, Oregon.

Status **finished**. GERS `218c29b3-2d8a-4088-8a92-ef89780bfa53`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000729.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**04000729 — Delaney--Edwards House (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/04000729-Text.pdf`, `04000729-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1845 vernacular farmhouse 2st gable end south + lower parlor wing perpendicular, hip wrap porch square posts, kitchen/woodshed additions, weatherboard; photo white farmhouse+wing

Model: bespoke `pipeline/manual/04000729.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 252 m2, GERS `218c29b3-2d8a-4088-8a92-ef89780bfa53`).
Eave 6.0 m, total 9.0 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, chim.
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

Files: script `pipeline/manual/04000729.py`; packet `models/oregon/by-gers/218c29b3-2d8a-4088-8a92-ef89780bfa53/model.gltf` +
`metadata.json` (140752 bytes, sha256 bd62607b48b0…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/04000729-Text.pdf`), nomination photos viewed (`04000729-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 long rear mass hid 1845 gable-end farmhouse, lower parlor wing and hip wrap porch; azimuth to south front, porch widened/deepened as wrap porch. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
