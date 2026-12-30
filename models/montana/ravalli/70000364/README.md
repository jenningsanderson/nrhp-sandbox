---
nrhp_ref: '70000364'
nrhp_refs_all:
- '70000364'
name: St. Mary's Church and Pharmacy
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: North Ave.
gers_id: f740a75c-83a6-4fdc-b4cf-71c63d32c80f
status: finished
publishable: true
held_reason: null
lon: -114.09615787619047
lat: 46.50779493809524
eave_height_m: 4.3
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000364
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: MAJOR merged footprint 26.4x25.0m/407m2 contains old church+pharmacy+1954 church;
    model occupies west strip only. Overture h3.68 rejected (tower ~12.5m w/ cross per photo proportions).
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/70000364.py
model_file: models/montana/ravalli/models-by-gers/f740a75c-83a6-4fdc-b4cf-71c63d32c80f.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09615787619047
  lat: 46.50779493809524
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000001500000057c1b9d026865cc02eeef5a402414740b04802c328865cc0e7278bb102414740c185e1c828865cc0718797f1004147401bb73de628865cc005476ef2004147406294b1eb28865cc024c2757bff404740a3b1513129865cc04e41237dff4047408c6f833529865cc0aed9ca4bfe404740c1b3f3ec28865cc0845a1d4afe4047404a52e3ef28865cc019068772fd404740441fe2d528865cc08446b071fd40474080db6edd28865cc0c7551b52fb404740da88cc0127865cc0a3db5c46fb404740692cabfa26865cc0a28d6d63fd4047403a63f3cc26865cc0780ec061fd40474069e78fc426865cc0ee940ed6ff404740f88d0af725865cc0711706d1ff4047404c8c65fa25865cc0a78c24e6fe404740e859ff9d23865cc09b5434d6fe4047402f206a9123865cc01750036102414740ec8090d126865cc09f05fc750241474057c1b9d026865cc02eeef5a402414740
  bbox:
  - -114.0962652
  - 46.5076683
  - -114.0959209
  - 46.5078947
  index_anchor_offset_m: 20.82
---

# 70000364 — St. Mary's Church and Pharmacy

North Ave., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `f740a75c-83a6-4fdc-b4cf-71c63d32c80f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/70000364.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

MAJOR merged footprint 26.4x25.0m/407m2 contains old church+pharmacy+1954 church; model occupies west strip only. Overture h3.68 rejected (tower ~12.5m w/ cross per photo proportions).

## Gaps

- East block of merged footprint (1954 new church, non-contributing) NOT modeled - contributing church+pharmacy only, in west strip; orientation of nave/tower within strip inferred from photo view towards southwest + pharmacy-north text
- Cupola dome approximated as pyramid; belfry X-railing simplified to rails
- Hand-carved altar/trim interior not modeled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**70000364 St. Mary's Church and Pharmacy — manual review**

Sources read/viewed: Text + Photos pp1,3. Nomination text canonical; accepted Overture footprint roots plan/size (see metadata footprintMismatch).

Renders: render1 (iteration 1), render2 (iteration 2, final). Compared render vs nomination photo(s); largest discrepancies fixed:

- Iter1 rear log band overlapped nave, cupola small -> iter2 lower rear prism, wider tower, larger cupola+cross, pharmacy north log block.

Remaining gaps/inference: East merged block (1954 church) excluded; dome as pyramid; orientation within west strip inferred.

Script: pipeline/manual/70000364.py (bespoke; shared _batch2_builder primitives + _finish_st packet writer). No generic generator, no photo textures.

### Independent review (2026-12-24, not sculptor) — fixed

Read nomination text cache + viewed photo pages (pdftoppm; 100002299 substitute Text pp25-26) vs render2, script, metadata. Render3: render3 (viewed vs photo).

Fixed largest discrepancies: Nave walls white in render2 but photo p1 (view SW) shows dark log nave with white front/tower - nave+gable infill now log; invented white connector and unsourced nave chimney removed; tower narrowed, cupola smaller two-stage dome approx + larger cross, belfry posts/rails all sides. East 1954 church block of merged footprint remains unmodeled (contributing pair in west strip only).

Remaining gaps: HELD aspects: orientation/massing within merged footprint inferred; pharmacy roof form weakly sourced; dome approximated; belfry X-railing simplified.
