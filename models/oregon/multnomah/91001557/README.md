---
nrhp_ref: '91001557'
nrhp_refs_all:
- '91001557'
name: White, Isam, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 311 NW. Twentieth Ave.
gers_id: 4fbf931e-a510-4aab-84c2-1bd6856cb87d
status: finished
publishable: true
held_reason: null
lon: -122.69273020833333
lat: 45.52513457916667
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001557
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91001557.py
model_file: models/oregon/multnomah/models-by-gers/4fbf931e-a510-4aab-84c2-1bd6856cb87d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69273020833333
  lat: 45.52513457916667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000180000000fb1660957ac5ec01fb699af37c346406eb99ff856ac5ec0151450f234c34640c24769db55ac5ec0620dbcff34c34640632827da55ac5ec03e65ebcf34c34640e08e26cd55ac5ec0983a23a534c34640b0dc77b155ac5ec0980c118134c34640fe90c88855ac5ec07a97416b34c34640ec0ece4c55ac5ec0e5d76a6a34c34640f2e5aa1e55ac5ec05046a68d34c346401632570655ac5ec062b197b734c3464040b1040855ac5ec0c143071335c34640c339347653ac5ec08cba7b2535c346409ae8989853ac5ec0b8ca13083bc3464081a32e6354ac5ec0538fd9fe3ac34640ab22dc6454ac5ec0d66df5413bc3464081446ee154ac5ec0c430163c3bc346400ae35de454ac5ec07cf4e1b43bc34640d4b25a0556ac5ec02ffb75a73bc346408dd5e6ff55ac5ec0127239b93ac346404b6df31057ac5ec0c478cdab3ac346405072e20657ac5ec0fb07910c39c34640398c385357ac5ec0a709360939c346406810d54a57ac5ec0ccb73eac37c346400fb1660957ac5ec01fb699af37c34640
  bbox:
  - -122.6928299
  - 45.5250371
  - -122.6925941
  - 45.5252596
  index_anchor_offset_m: 2.84
---

# 91001557 — White, Isam, House

311 NW. Twentieth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `4fbf931e-a510-4aab-84c2-1bd6856cb87d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001557.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001557 — White, Isam, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival weatherboard east facade, main hip roof flat balustraded side-wing roofs, attic set back gable wall dormers E/N, rounded 2st south bay, classical porch columns; photo east facade

Model: bespoke `pipeline/manual/91001557.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 359 m2, GERS `4fbf931e-a510-4aab-84c2-1bd6856cb87d`).
Eave 7.6 m, total 11.4 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: main hip shallow, attic dormers buried; ridge raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91001557.py`; packet `models/oregon/by-gers/4fbf931e-a510-4aab-84c2-1bd6856cb87d/model.gltf` +
`metadata.json` (132084 bytes, sha256 582503ddb5f8…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: attic wall dormers, rounded south bay and classical porch were buried boxes/slab; enlarged wall dormers, rounded bay prism and columned porch added.

Regenerated from bespoke `pipeline/manual/91001557.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
