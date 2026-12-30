---
nrhp_ref: '99000606'
nrhp_refs_all:
- '99000606'
name: Miller, Claude Hayes, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 13051 SE Claybourne St.
gers_id: add8486b-166d-4530-9584-954b0af73bdc
status: finished
publishable: true
held_reason: null
lon: -122.52872441111111
lat: 45.475030877777776
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000606.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000606.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000606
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
source_script: pipeline/manual/99000606.py
model_file: models/oregon/multnomah/models-by-gers/add8486b-166d-4530-9584-954b0af73bdc.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.52872441111111
  lat: 45.475030877777776
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000050cb6a15d8a15ec0194a37d3cebc4640cd48731ad8a15ec01c5cdf2ccabc46405130630ad6a15ec0339ead28cabc464033d29c06d6a15ec0f65fe7a6cdbc4640f2cea10cd5a15ec0cce039a5cdbc464034901d0ad5a15ec042678819d0bc4640aaebf593d6a15ec09665e31cd0bc4640090b3895d6a15ec0c64bdccfcebc464050cb6a15d8a15ec0194a37d3cebc4640
  bbox:
  - -122.5288149
  - 45.4749194
  - -122.5286279
  - 45.4751011
  index_anchor_offset_m: 6.75
---

# 99000606 — Miller, Claude Hayes, House

13051 SE Claybourne St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `add8486b-166d-4530-9584-954b0af73bdc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000606.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000606 — Miller, Claude Hayes, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/99000606-Text.pdf, 99000606-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1.5st Craftsman bungalow shiplap/weatherboard, gable parallel street, large shed dormer front, full-width front porch boxed/battered supports, trellises; photo bungalow porch dormer

Model: bespoke `pipeline/manual/99000606.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 206 m2, GERS `add8486b-166d-4530-9584-954b0af73bdc`).
Eave 3.9 m, total 6.6 m, roof `gable`, floors/opening rows 2,
front azimuth ~270deg. Features written in script: porch_wide, dormers:1, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/99000606.py`; packet `models/oregon/by-gers/add8486b-166d-4530-9584-954b0af73bdc/model.gltf` +
`metadata.json` (117567 bytes, sha256 22363af3364c…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000606-Text.pdf`), nomination photos viewed (`99000606-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: large shed dormer was a tiny gabled dormer; wide shed dormer with ribbon windows and battered porch supports added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
