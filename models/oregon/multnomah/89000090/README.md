---
nrhp_ref: '89000090'
nrhp_refs_all:
- '89000090'
name: Hawthorne, Rachel Louise, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1007 SE 12th
gers_id: 41e43851-c339-44f6-8439-67ce7f7e9fd6
status: finished
publishable: true
held_reason: null
lon: -122.6539478
lat: 45.5156347
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000090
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
source_script: pipeline/manual/89000090.py
model_file: models/oregon/multnomah/models-by-gers/41e43851-c339-44f6-8439-67ce7f7e9fd6.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000090 — Hawthorne, Rachel Louise, House

1007 SE 12th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `41e43851-c339-44f6-8439-67ce7f7e9fd6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000090.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Belvedere approximated dormers; spindlework schematic
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000090 — Hawthorne, Rachel Louise, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89000090-Text.pdf`, `89000090-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Queen Anne asymmetrical, hip roof E-W axis intersected north gable over polygonal bay, jerkinhead dormer horseshoe window on 2st polygonal bay east front, belvedere hip-on-hip above entrance, wrap-around porch SE spindlework frieze turned columns round conical-roof appendage, shiplap 1st/patterned shingles 2nd, 3 brick chimneys; photos east front porch+round appendage+bay+belvedere

Model: bespoke `pipeline/manual/89000090.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 182 m2, GERS `41e43851-c339-44f6-8439-67ce7f7e9fd6`).
Eave 6.6 m, total 10.4 m, roof `hip`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: porch, tower, bay, dormer2, chimney3, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Belvedere approximated dormers; spindlework schematic. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89000090.py`; packet `models/oregon/by-gers/41e43851-c339-44f6-8439-67ce7f7e9fd6/model.gltf` +
`metadata.json` (121485 bytes, sha256 8e63be2d8efe…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000090-Text.pdf`), nomination photos viewed (`89000090-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: main hip axis is east-west (Sec7), script axis was north-south; axis corrected and belvedere with hip-on-hip roof above entrance added (photo). Regenerated bespoke script (no procedural generator), render3 saved: render3.
