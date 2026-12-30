---
nrhp_ref: '05001151'
nrhp_refs_all:
- '05001151'
name: Portland Garden Club
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1132 SW Vista Ave.
gers_id: e132c134-e7d6-439e-90d0-2bd2e03417a1
status: finished
publishable: true
held_reason: null
lon: -122.69794837333333
lat: 45.52008874
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001151
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05001151.py
model_file: models/oregon/multnomah/models-by-gers/e132c134-e7d6-439e-90d0-2bd2e03417a1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69794837333333
  lat: 45.52008874
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000a4e59bc8a7ac5ec093cdb0ac8fc24640ce6449caa7ac5ec07f3caa5093c2464025e65949abac5ec0977e784c93c24640baa5304aabac5ec07eac3b7194c2464031a880c5abac5ec07eac3b7194c24640258799c7abac5ec0d6d127a897c246404e2e217aadac5ec01893a3a597c2464024af7378adac5ec05bbcb3d194c2464042b11534adac5ec0ef7b8ad294c2464024534f30adac5ec0da09e5338fc2464013bde71bacac5ec06fc9bb348fc246407efd101bacac5ec046da7c128ec24640bb7aba5faaac5ec0051901158ec246401a9afc60aaac5ec03fcf55a98fc24640a4e59bc8a7ac5ec093cdb0ac8fc24640
  bbox:
  - -122.6980882
  - 45.5199607
  - -122.6977407
  - 45.5202532
  index_anchor_offset_m: 4.23
---

# 05001151 — Portland Garden Club

1132 SW Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e132c134-e7d6-439e-90d0-2bd2e03417a1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001151.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001151 — Portland Garden Club, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 1st NW Regional closed-L legs ~81ft wood vertical redwood siding, broad dark hip deep eaves, extensive glass E, Vista facade screened; photo W
Model: eave 4.2m total 6.4m, rooted in Overture footprint/GERS e132c134-e7d6-439e-90d0-2bd2e03417a1 (492m2), bespoke script pipeline/manual/05001151.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/05001151.py; models/oregon/by-gers/e132c134-e7d6-439e-90d0-2bd2e03417a1/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/05001151.py`: floor-to-ceiling glass E/inner-L + deep-eave band; redwood colour kept.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
