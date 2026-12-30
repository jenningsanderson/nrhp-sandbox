---
nrhp_ref: '89001862'
nrhp_refs_all:
- '89001862'
name: MacMaster, William and Annie, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1041 SW. Vista Ave.
gers_id: 74d4ffde-b6e3-4c8e-a434-e989712f4782
status: finished
publishable: true
held_reason: null
lon: -122.69858106153846
lat: 45.520694
eave_height_m: 7.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001862
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89001862.py
model_file: models/oregon/multnomah/models-by-gers/74d4ffde-b6e3-4c8e-a434-e989712f4782.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69858106153846
  lat: 45.520694
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000682c5041b4ac5ec02fc44549a3c246405c0b6943b4ac5ec01beb877da7c24640fda36fd2b4ac5ec0872bb17ca7c24640926346d3b4ac5ec08c2a68ffa8c246406269e047b5ac5ec0f76a91fea8c246406269e047b5ac5ec07416ac27a9c246409c645012b7ac5ec04a97fe25a9c2464073e5a210b7ac5ec052d66f26a6c246404f232d95b7ac5ec0bd169925a6c2464025a47f93b7ac5ec08f705af0a2c24640a9d326f3b4ac5ec04dafdef2a2c24640a9d326f3b4ac5ec09b046f48a3c24640682c5041b4ac5ec02fc44549a3c24640
  bbox:
  - -122.698705
  - 45.5205975
  - -122.6985019
  - 45.5207872
  index_anchor_offset_m: 4.99
---

# 89001862 — MacMaster, William and Annie, House

1041 SW. Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `74d4ffde-b6e3-4c8e-a434-e989712f4782`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001862.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001862 — MacMaster, William and Annie, House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival 1895 Whidden&Lewis, 2.5st weatherboard brick foundation, 29x67ft long N-S, hipped roof attic cornice Classical entablature, pilaster corners round-arch dormers, 2st polygonal bay north facade, Palladian stair window, colossal tetrastyle Greek Doric portico east + inner portico deck. Photos aerial/east portico, west dormers/bay

Model: bespoke `pipeline/manual/89001862.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 288 m2, GERS `74d4ffde-b6e3-4c8e-a434-e989712f4782`).
Eave 7.4 m, total 10.0 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip roof scaled 0.92; portico columns seated on front edge.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89001862.py`; packet `models/oregon/by-gers/74d4ffde-b6e3-4c8e-a434-e989712f4782/model.gltf` +
`metadata.json` (120081 bytes, sha256 4e64be29492a8a2e…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/89001862.py`: colossal portico read, but two-story polygonal north bay and inner portico deck were missing; added bay and deck band. Regenerated; render3 viewed (render3). Verdict: Publishable.
