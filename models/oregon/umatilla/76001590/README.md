---
nrhp_ref: '76001590'
nrhp_refs_all:
- '76001590'
name: Saling, Isham, House
state: oregon
county: Umatilla
county_slug: umatilla
city: Weston
address: Off OR 204
gers_id: 7167f577-0996-46f8-bcec-9a35a70d2e57
status: finished
publishable: true
held_reason: null
lon: -118.42489483333333
lat: 45.81650158888888
eave_height_m: 7.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001590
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
source_script: pipeline/manual/76001590.py
model_file: models/oregon/umatilla/models-by-gers/7167f577-0996-46f8-bcec-9a35a70d2e57.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.42489483333333
  lat: 45.81650158888888
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000db696b44309b5dc003c2983e85e846405d5320b3339b5dc09e865e3585e84640aa3583ae339b5dc00572e4dc81e846402d2e443d339b5dc02ff191de81e84640986e6d3c339b5dc04d52f41b81e84640416326512f9b5dc0474d052681e84640ca0116542f9b5dc0b7442e3883e8464052cb7b41309b5dc0f805aa3583e84640db696b44309b5dc003c2983e85e84640
  bbox:
  - -118.4250305
  - 45.8164401
  - -118.424763
  - 45.8165663
  index_anchor_offset_m: 1.97
---

# 76001590 — Saling, Isham, House

Off OR 204, Weston, Umatilla County, Oregon.

Status **finished**. GERS `7167f577-0996-46f8-bcec-9a35a70d2e57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001590.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**76001590 — Saling, Isham, House (Weston)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/76001590-Text.pdf`, `76001590-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1880 Italian Villa 2st red brick truncated hip (belvedere removed c1947), full front porch, brick kitchen wing, segmental-arch 1st round-head upper openings, 12ft ceilings; photo brick porch arches

Model: bespoke `pipeline/manual/76001590.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 253 m2, GERS `7167f577-0996-46f8-bcec-9a35a70d2e57`).
Eave 7.4 m, total 9.6 m, roof `hip`, floors/opening rows 2.
Features written in script: porch, archwin, chim.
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

Files: script `pipeline/manual/76001590.py`; packet `models/oregon/by-gers/7167f577-0996-46f8-bcec-9a35a70d2e57/model.gltf` +
`metadata.json` (215630 bytes, sha256 eaeccb9f1b8f…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/76001590-Text.pdf`), nomination photos viewed (`76001590-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: full front porch was a thin strip under truncated hip; porch deepened/widened, azimuth to west front elevation with arched openings. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
