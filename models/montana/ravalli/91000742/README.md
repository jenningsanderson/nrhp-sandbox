---
nrhp_ref: '91000742'
nrhp_refs_all:
- '91000742'
name: Fulton, Charles, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 377 Fifth St.
gers_id: 9800cb9d-97d4-4519-b4b3-ef4616d9404a
status: finished
publishable: true
held_reason: null
lon: -114.0906849076923
lat: 46.50593601538461
eave_height_m: 3.35
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000742
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 15.0x17.5m/178m2 includes porches+SE additions and is larger than the
    historic cross-gable core; walls follow polygon exactly, roof massing concentrated on north block.
    Overture h5.10 vs ridge 5.55.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000742.py
model_file: models/montana/ravalli/models-by-gers/9800cb9d-97d4-4519-b4b3-ef4616d9404a.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.0906849076923
  lat: 46.50593601538461
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d0000006e516683cc855cc09db58075c1404740ebb76576cc855cc030d978b0c54047403cc159a5cf855cc08f0fc4c3c5404740ae1d7baccf855cc013b2987dc3404740ae2017e6ce855cc02bf46679c3404740d89fc4e7ce855cc055bbcbeac24047409785c0dbcd855cc0aebe15e4c24047407f43f2dfcd855cc04ab72572c140474043424aa2cd855cc0b5f74e71c14047400281cea4cd855cc062e58695c040474026d016c6cc855cc0e5677e90c04047409d3127c3cc855cc0c7342e77c14047406e516683cc855cc09db58075c1404740
  bbox:
  - -114.0908004
  - 46.5058766
  - -114.0906044
  - 46.5060353
  index_anchor_offset_m: 19.73
---

# 91000742 — Fulton, Charles, House

377 Fifth St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `9800cb9d-97d4-4519-b4b3-ef4616d9404a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000742.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 15.0x17.5m/178m2 includes porches+SE additions and is larger than the historic cross-gable core; walls follow polygon exactly, roof massing concentrated on north block. Overture h5.10 vs ridge 5.55.

## Gaps

- Garage + root cellar (contributing) excluded - house only
- Spindle frieze/stick balustrade simplified to rails+posts; turned posts as square posts
- South/rear fenestration inferred; additions' individual roofs merged into main roof mass

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000742 Fulton House — manual review**

Sources read/viewed: Text S7 + Photos pp1,3. Nomination text canonical; accepted Overture footprint roots plan/size (see metadata footprintMismatch).

Renders: render1 (iteration 1), render2 (iteration 2, final). Compared render vs nomination photo(s); largest discrepancies fixed:

- Iter1 whole-footprint gable twisted over SE additions -> iter2 main prism over north block + low SE-addition roof + west/NE cross-gable prisms; porches NW/NE, 3 chimneys.

Remaining gaps/inference: Cross-gable valleys approximated by intersecting prisms; spindle frieze simplified; garage/root cellar excluded.

Script: pipeline/manual/91000742.py (bespoke; shared _batch2_builder primitives + _finish_st packet writer). No generic generator, no photo textures.

### Independent review (2026-12-24, not sculptor) — fixed

Read nomination text cache + viewed photo pages (pdftoppm; 100002299 substitute Text pp25-26) vs render2, script, metadata. Render3: render3 (viewed vs photo).

Fixed largest discrepancies: SE-addition roof prism overhung walls >1m (shrunk); no porch doors (added two per porch per text); porch end-posts only (intermediate posts); saturated-red chimneys muted to photo. Bowtie openings fixed in shared builder (quad openings, trim expanded both dims, min-depth painter sort).

Remaining gaps: Cross-gable valleys approximated; spindle frieze simplified; garage/root cellar excluded; footprint includes porches+SE additions.
