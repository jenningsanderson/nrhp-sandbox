---
nrhp_ref: '100002299'
nrhp_refs_all:
- '100002299'
name: St. Mary Peak Lookout
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: St. Mary Peak, Stevensville Ranger Dist., Bitterroot NF
gers_id: 2575627f-97ee-4334-a8af-ddfecfcaf1d9
status: finished
publishable: true
held_reason: null
lon: -114.2437838
lat: 46.511765
eave_height_m: 4.99
total_height_m: 7.14
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002299
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 6.7x5.5m/37m2 = cab+catwalk extent (cab itself 4.27m sq per text); Overture
    h13.0 rejected - total modeled ~6.5m (8ft base+cab+roof).
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100002299.py
model_file: models/montana/ravalli/models-by-gers/2575627f-97ee-4334-a8af-ddfecfcaf1d9.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.2437838
  lat: 46.511765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000002ec901bb9a8f5cc01d7233dc804147405e81e849998f5cc01d7233dc804147405e81e849998f5cc0cfa0a17f824147402ec901bb9a8f5cc0cfa0a17f824147402ec901bb9a8f5cc01d7233dc80414740
  bbox:
  - -114.243819
  - 46.511745
  - -114.243731
  - 46.511795
  index_anchor_offset_m: 11.32
---

# 100002299 — St. Mary Peak Lookout

St. Mary Peak, Stevensville Ranger Dist., Bitterroot NF, Stevensville, Ravalli County, Montana.

Status **finished**. GERS `2575627f-97ee-4334-a8af-ddfecfcaf1d9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002299.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 6.7x5.5m/37m2 = cab+catwalk extent (cab itself 4.27m sq per text); Overture h13.0 rejected - total modeled ~6.5m (8ft base+cab+roof).

## Gaps

- Photos PDF not digitized - substitute embedded nomination photos Text pp25-26 viewed, cited
- Guy wires + radio antenna omitted (thin lines)
- Stone base is flat color, no rubble texture; stair stringers simplified to treads

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100002299 St. Mary Peak Lookout — manual review**

Sources read/viewed: Text S7 + embedded Text PDF pp25-26 photos (Photos PDF NOT digitized, placeholder PNG; substitute cited). Nomination text canonical; accepted Overture footprint roots plan/size (see metadata footprintMismatch).

Renders: render1 (iteration 1), render2 (iteration 2, final). Compared render vs nomination photo(s); largest discrepancies fixed:

- Iter1 glass band too tall/stone too wide/rails spaghetti -> iter2 taller siding band, narrower tapered stone base, thicker mullions, box rails.

Remaining gaps/inference: Guy wires/antenna omitted; rubble texture flat; render outlines exaggerate thin rails.

Script: pipeline/manual/100002299.py (bespoke; shared _batch2_builder primitives + _finish_st packet writer). No generic generator, no photo textures.

### Independent review (2026-12-24, not sculptor) — fixed

Read nomination text cache + viewed photo pages (pdftoppm; 100002299 substitute Text pp25-26) vs render2, script, metadata. Render3: render3 (viewed vs photo).

Fixed largest discrepancies: Mullions buried in solid glass band (now proud white mullions + three-light horizontal division, per substitute Text pp25-26 photos); catwalk rails/posts thickened; stair handrail added. Photos PDF not digitized - substitute cited, as before.

Remaining gaps: Guy wires/antenna omitted; rubble texture flat; stone base blocky; stair stringers simplified.
