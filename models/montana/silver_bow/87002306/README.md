---
nrhp_ref: '87002306'
nrhp_refs_all:
- '87002306'
name: Madison Grade School
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 45 E. Greenwood
gers_id: a7234907-c2eb-48f1-b079-4cae883250be
status: finished
publishable: true
held_reason: null
lon: -112.53630740000001
lat: 45.9897682
eave_height_m: 4.6
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002306
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002306.py
model_file: models/montana/silver_bow/models-by-gers/a7234907-c2eb-48f1-b079-4cae883250be.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.53630740000001
  lat: 45.9897682
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1.json
  footprint_wkb_hex: 010300000001000000050000006fbc3b3256225cc0b3b112f3acfe4640cc2555db4d225cc0b3b112f3acfe4640cc2555db4d225cc01afcfd62b6fe46406fbc3b3256225cc01afcfd62b6fe46406fbc3b3256225cc0b3b112f3acfe4640
  bbox:
  - -112.536511
  - 45.989653
  - -112.536002
  - 45.989941
  index_anchor_offset_m: 38.51
---

# 87002306 — Madison Grade School

45 E. Greenwood, Butte, Silver Bow County, Montana.

Status **finished**. GERS `a7234907-c2eb-48f1-b079-4cae883250be`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002306.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Rectangle merges 1917 school + 1955 rear extension; gable projections not traced
- Rear extension modelled as flat-roof north strip
- Terra-cotta detail simplified to bands/towers

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87002306 Madison Grade School — REVIEW (Missoula+singles churn B 2026-12-28)**

County: Silver Bow (silver_bow)  Match: matched GERS a7234907-c2eb-48f1-b079-4cae883250be assumptive=True tier B distanceM 14.74
Evidence: Nearest a7234907 (14.7m, 1261.8m2, 39.4x31.8m rectangle, ML h4.78) accepted assumptive: contains 45 West Greenwood Avenue (listed 45 E Greenwood); rectangle merges 1917 school + 1955 rear extension, gable projections not traced; Other candidates are S Colorado St houses 25m+, no school scale/address

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002306.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002306.pdf (cache conflation/missoula-singles-churn/cache/87002306-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 bespoke sculpt from Section 7 + photos, rooted in Overture 2026-12-16.0 footprint
- render2 largest render-vs-photo discrepancy fixed (roof/orientation/porch/viewpoint per script comments)
- render3 same-agent critical judge pass fix applied; scores below

### Critical judge (same-agent second pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 4, 'materials': 3.5, 'footprintFit': 3} mean 3.5. Footprint-fit <2.5 => held demote.

### Gaps
- Rectangle merges 1917 school + 1955 rear extension; gable projections not traced
- Rear extension modelled as flat-roof north strip
- Terra-cotta detail simplified to bands/towers

Result: finished models/montana/silver_bow/models-by-gers/a7234907-c2eb-48f1-b079-4cae883250be.gltf bytes=139145 sha256=d63797b84b1f530c261660de43a750dac38a7645c313954f0994b37192e399bd
