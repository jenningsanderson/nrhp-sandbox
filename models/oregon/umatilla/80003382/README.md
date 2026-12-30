---
nrhp_ref: '80003382'
nrhp_refs_all:
- '80003382'
name: Sommerville, Edgar, House
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 104 SE 5th St.
gers_id: 60040e5c-c482-4274-aa7f-1271021543ce
status: finished
publishable: true
held_reason: null
lon: -118.7827616888889
lat: 45.67470904444444
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003382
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
source_script: pipeline/manual/80003382.py
model_file: models/oregon/umatilla/models-by-gers/60040e5c-c482-4274-aa7f-1271021543ce.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.7827616888889
  lat: 45.67470904444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000a678019b18b25dc035cde0945ed64640816500031cb25dc0dca1bcea5cd646403f90172d1bb25dc002ccc69459d6464059541fa317b25dc0fbeeb14f5bd6464012d3cfe517b25dc0482a9d595cd646403c55192117b25dc08f7a3eb95cd646407d89c27817b25dc0944be3175ed646405f56725f18b25dc0ac037ba75dd64640a678019b18b25dc035cde0945ed64640
  bbox:
  - -118.7829597
  - 45.6746088
  - -118.7826617
  - 45.6747614
  index_anchor_offset_m: 5.84
---

# 80003382 — Sommerville, Edgar, House

104 SE 5th St., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `60040e5c-c482-4274-aa7f-1271021543ce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003382.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Cruciform roof simplified single gable; gazebo as octagonal tower
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003382 — Sommerville, Edgar, House (Pendleton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/80003382-Text.pdf`, `80003382-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Queen Anne vernacular Pendleton type pristine white exterior, 2st cruciform gabled farmhouse enfolded massive sweeping roof, verandas dormers chimneys short/octagonal tower attached gazebo, approached NW/SW, west elevation 5th St; photos north/west sweeping roof wraparound veranda round tower/gazebo

Model: bespoke `pipeline/manual/80003382.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 231 m2, GERS `60040e5c-c482-4274-aa7f-1271021543ce`).
Eave 6.2 m, total 9.4 m, roof `gable_perp`, floors/opening rows 2,
front azimuth ~270deg. Features written in script: porch, tower, dormer2, chimney2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Cruciform roof simplified single gable; gazebo as octagonal tower. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/80003382.py`; packet `models/oregon/by-gers/60040e5c-c482-4274-aa7f-1271021543ce/model.gltf` +
`metadata.json` (132119 bytes, sha256 8afdd9532de4…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003382-Text.pdf`), nomination photos viewed (`80003382-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: circular gazebo with conical roof (NW, Sec7/photo) was missing and chimneys are four (was two); gazebo added opposite octagonal tower. Regenerated bespoke script (no procedural generator), render3 saved: render3.
