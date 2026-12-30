---
nrhp_ref: '79002088'
nrhp_refs_all:
- '79002088'
name: Campbell, Robert E., House
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 890 Aspen Dr.
gers_id: 51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa
status: finished
publishable: true
held_reason: null
lon: -123.04292823333334
lat: 44.053676644444444
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002088
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: Held after independent review. Demoted
    by reviewer.'
sculpt: sculpt.py
source_script: pipeline/manual/79002088.py
model_file: models/oregon/lane/models-by-gers/51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.04292823333334
  lat: 44.053676644444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000009000000579cc5e6bec25ec0821fd5b0df0646409e7939ecbec25ec0e0c5b1e4e00646408c643497c0c25ec0d48dc1d4e00646404487c091c0c25ec00ba7bba1df064640cd847016c0c25ec0f364eda5df064640b00fa100c0c25ec0ccc9d5d9da064640c3b178fbbdc25ec02b0021edda064640e0264811bec25ec0529b38b9df064640579cc5e6bec25ec0821fd5b0df064640
  bbox:
  - -123.0430048
  - 44.0535538
  - -123.0428456
  - 44.0537382
  index_anchor_offset_m: 3.75
---

# 79002088 — Campbell, Robert E., House

890 Aspen Dr., Springfield, Lane County, Oregon.

Status **finished**. GERS `51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002088.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Polygon oversize ~194m2 vs T plan+porches; fit borderline 2.5

## Judge / review summary

Review verdicts: Verdict: Publishable | Verdict: Held after independent review. Demoted by reviewer.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002088 — Campbell, Robert E., House, Springfield**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st Gothic Revival T-form shiplap plank, main front gable east 16x20ft central entry porch deck, lancet glazed door pointed arch transom over entry, north wing 15x40ft recessed porch jigsaw honeysuckle, 4/4 sash, 2 brick chimneys main ornate cast-tile hearts/stars; photos east front, chimney detail, west/south, lancet detail (footprint larger than 1162sqft ground floor incl porches - caveat)
Model: eave 4.6 m, total 8.4 m, floors 1, roof gable-front, front azimuth 90, GERS 51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa, footprint area 194 m2, queue height 6.180795192718506, queue floors None, score 77.5. Bespoke features: pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.6,depth=0.8); porch_front(b,FRONT,0.8,2.4,3.2,4); balconies_front(b,FRONT,2,6.2,count=1)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: front porch/deck too shallow, ornate chimney buried; deepened porch, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/79002088.py; models/oregon/by-gers/51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa/model.gltf + metadata.json; render1, render2, 79002088-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review. Demoted by reviewer.

Re-read Section 7 from `conflation/oregon/cache/79002088-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/79002088-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: DEMOTED to held: Section 7 ground floor is 1,162sqft (108m2; 16x20ft front + 15x40ft wing), but the footprint is 194m2 (1.8x) spanning 12.7x20.4m, merging adjacent/deck mass; render2 is oversize against the compact Gothic T-form photo. Needs rematch/split.

Regenerated from bespoke `pipeline/manual/79002088.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
