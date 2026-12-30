---
nrhp_ref: '87000681'
nrhp_refs_all:
- '87000681'
name: Kistner, Dr. Frank B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5400 S.W. Hewett Blvd.
gers_id: 2bf3b348-ec0c-4490-9730-3a97ad98c3e5
status: finished
publishable: true
held_reason: null
lon: -122.7328903
lat: 45.5018251
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000681.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000681.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000681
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
source_script: pipeline/manual/87000681.py
model_file: models/oregon/multnomah/models-by-gers/2bf3b348-ec0c-4490-9730-3a97ad98c3e5.gltf
index: models/oregon/multnomah/index.yaml
---

# 87000681 — Kistner, Dr. Frank B., House

5400 S.W. Hewett Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2bf3b348-ec0c-4490-9730-3a97ad98c3e5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000681.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000681 — Kistner, Dr. Frank B., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/87000681-Text.pdf, 87000681-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st English Cottage whitewashed brick, steep gable/hip/dormer roof, north facade 2 gabled wings cedar siding upper, 2 chimneys, 10800sqft; photo brick cottage steep roofs

Model: bespoke `pipeline/manual/87000681.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 430 m2, GERS `2bf3b348-ec0c-4490-9730-3a97ad98c3e5`).
Eave 6.2 m, total 9.8 m, roof `gable`, floors/opening rows 2,
front azimuth ~18deg. Features written in script: gablets:2, dormers:2, chimneys:2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87000681.py`; packet `models/oregon/by-gers/2bf3b348-ec0c-4490-9730-3a97ad98c3e5/model.gltf` +
`metadata.json` (184921 bytes, sha256 c4d092fe27ad…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000681-Text.pdf`), nomination photos viewed (`87000681-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: two gabled north wings read as narrow dormer panels and arched entry missing; enlarged wing gablets, cedar upper band and arched entry added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
