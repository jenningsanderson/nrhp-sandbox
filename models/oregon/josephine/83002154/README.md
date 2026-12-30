---
nrhp_ref: '83002154'
nrhp_refs_all:
- '83002154'
name: Ahlf, John and Susanna, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 762 NW 6th St.
gers_id: 4803c941-7fa6-4c53-83b6-a3b7de1f31df
status: finished
publishable: true
held_reason: null
lon: -123.32384668
lat: 42.44557284
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002154.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002154.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002154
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
source_script: pipeline/manual/83002154.py
model_file: models/oregon/josephine/models-by-gers/4803c941-7fa6-4c53-83b6-a3b7de1f31df.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32384668
  lat: 42.44557284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c5f13279b9d45ec0bbf8911106394540f5d72b2cb8d45ec0429ce2cc0a39454041c8c38cbad45ec02926ca390c39454011e2cad9bbd45ec00ec3a27d07394540c5f13279b9d45ec0bbf8911106394540
  bbox:
  - -123.3239655
  - 42.4454977
  - -123.323741
  - 42.4456856
  index_anchor_offset_m: 2.14
---

# 83002154 — Ahlf, John and Susanna, House

762 NW 6th St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `4803c941-7fa6-4c53-83b6-a3b7de1f31df`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002154.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bargeboard/dentil ornament schematic
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002154 — Ahlf, John and Susanna, House (Grants Pass)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/83002154-Text.pdf`, `83002154-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Queen Anne 2.5st on high basement ~36x58ft, hip roof wood shingles, hip dormer each facet, channel siding, flared fishscale belt between stories, two-story veranda SE corner turned posts, polygonal bay east, principal facade south/most visible east Sixth St; photos east front double veranda+bay+dormers

Model: bespoke `pipeline/manual/83002154.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 223 m2, GERS `4803c941-7fa6-4c53-83b6-a3b7de1f31df`).
Eave 7.4 m, total 10.6 m, roof `hip`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: porch2, bay, dormer2, chimney2, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Bargeboard/dentil ornament schematic. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/83002154.py`; packet `models/oregon/by-gers/4803c941-7fa6-4c53-83b6-a3b7de1f31df/model.gltf` +
`metadata.json` (118594 bytes, sha256 b958a5dfeac5…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/83002154-Text.pdf`), nomination photos viewed (`83002154-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: pedimented gable crowning east polygonal bay and flared fishscale belt (Sec7/photo) were missing/plain; added bay gablet and accent belt. Regenerated bespoke script (no procedural generator), render3 saved: render3.
