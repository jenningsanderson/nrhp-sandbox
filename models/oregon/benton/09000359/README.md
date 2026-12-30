---
nrhp_ref: 09000359
nrhp_refs_all:
- 09000359
name: Willamette Community and Grange Hall
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 27555 Greenberry Rd.
gers_id: 855733ac-9fa8-4fa4-9d49-ae25fe7664a2
status: finished
publishable: true
held_reason: null
lon: -123.27598121428571
lat: 44.45512008095238
eave_height_m: 6.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000359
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
source_script: pipeline/manual/09000359.py
model_file: models/oregon/benton/models-by-gers/855733ac-9fa8-4fa4-9d49-ae25fe7664a2.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.27598121428571
  lat: 44.45512008095238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000dff714a5a9d15ec05ba9b1ce423a46408bf9b9a1a9d15ec0ae03311a433a46407f7676e8aad15ec049f60835433a4640081566ebaad15ec01f1b37eb423a4640d8481284abd15ec0d854ccf7423a46408461c092abd15ec097c79a91413a46405bb16433acd15ec0e4c0069f413a46404fa78647acd15ec062ba10ab3f3a46407912c770abd15ec02d0373993f3a4640cc102274abd15ec01b6a6f4b3f3a46406ec905c2a9d15ec01b3c5d273f3a4640af8a81bfa9d15ec04b1c1e673f3a4640fd6f80f4a8d15ec0aa2457563f3a4640506edbf7a8d15ec0b0cd21043f3a4640f8cf89f3a6d15ec00aa359d93e3a46403a63f3cca6d15ec097091a8e423a4640227d4919a7d15ec0a846f993423a46402d9e3017a7d15ec05ba9b1ce423a464015e3fc4da8d15ec061dcb2e8423a464009c21550a8d15ec02bf702b3423a4640dff714a5a9d15ec05ba9b1ce423a4640
  bbox:
  - -123.2761401
  - 44.455043
  - -123.2758057
  - 44.455176
  index_anchor_offset_m: 2.61
---

# 09000359 — Willamette Community and Grange Hall

27555 Greenberry Rd., Corvallis, Benton County, Oregon.

Status **finished**. GERS `855733ac-9fa8-4fa4-9d49-ae25fe7664a2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000359.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**09000359 — Willamette Community and Grange Hall (Corvallis)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text with embedded photos (Photos PDF not digitized). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st Georgian Revival rectangular 66x36ft wood lap siding, shallow hip roof, projecting gabled bays N/S, east double-door flat porch square posts, beltcourse/frieze/watertable, brick chimneys; embedded photos in Text (Photos PDF not digitized) ext/interior viewed

Model: bespoke `pipeline/manual/09000359.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 313 m2, GERS `855733ac-9fa8-4fa4-9d49-ae25fe7664a2`).
Eave 6.4 m, total 8.4 m, roof `hip_prism`.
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


Files: script `pipeline/manual/09000359.py`; packet `models/oregon/by-gers/855733ac-9fa8-4fa4-9d49-ae25fe7664a2/model.gltf` +
`metadata.json` (129790 bytes, sha256 eb2d5d8462cc87d2…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: shallow hip roof (embedded photos re-viewed) was a slab with four stray floating gablets; main hip rebuilt footprint-following and stray gablets removed (projecting gabled bays remain a gap).

Regenerated from bespoke `pipeline/manual/09000359.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
