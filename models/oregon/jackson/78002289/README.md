---
nrhp_ref: '78002289'
nrhp_refs_all:
- '78002289'
name: Lithia Springs Hotel
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 212 E. Main St.
gers_id: b7588293-5a54-4368-9dcb-e809161f7730
status: finished
publishable: true
held_reason: null
lon: -122.712959595
lat: 42.195822129999996
eave_height_m: 12.3
total_height_m: 29.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002289
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: PUBLISHABLE. | Verdict: PUBLISHABLE. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002289.py
model_file: models/oregon/jackson/models-by-gers/b7588293-5a54-4368-9dcb-e809161f7730.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.712959595
  lat: 42.195822129999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000140000001812e62ca2ad5ec0de9d6b4e14194540a75604a4a2ad5ec0385f364b13194540cfb238ada5ad5ec09a232bbf0c194540b29fc552a4ad5ec0955286600b19454000cadfbda3ad5ec05f679eb70c19454089ca2b7ca2ad5ec06bd3d85e0b194540c558a65fa2ad5ec01e3691990b19454037ecad37a0ad5ec0f5d6c05609194540203a4e1b9fad5ec0be2d58aa0b1945402ca688c29dad5ec001231e3f0a194540874215489aad5ec00380be8811194540c3fea14f9aad5ec0d3fb21911119454084e51945a0ad5ec018d8bedb17194540ddb419a7a1ad5ec0e388b5f814194540bf8465c7a1ad5ec02578431a1519454030f88fe0a1ad5ec05bd3bce31419454048687000a2ad5ec019b61c9e141945400762d9cca1ad5ec04f11966714194540c5ce6ff3a1ad5ec02b3bb313141945401812e62ca2ad5ec0de9d6b4e14194540
  bbox:
  - -122.7132371
  - 42.1955975
  - -122.7125416
  - 42.1960406
  index_anchor_offset_m: 7.77
---

# 78002289 — Lithia Springs Hotel

212 E. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `b7588293-5a54-4368-9dcb-e809161f7730`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002289.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 9.27 rejected (9 stories); total 29.65m from text floor heights+parapet/crown
- Footprint includes SE ballroom extension, modelled at wing height (labelled); tower placed at SE end of Main edge per 50ft tower+70ft wing=120ft face
- Fire escape omitted (later addition, photo-era); eagles abstracted as accent blocks

## Judge / review summary

Review verdicts: Verdict: PUBLISHABLE. | Verdict: PUBLISHABLE. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002289 Lithia Springs Hotel, Ashland — REVIEW**

Sources: Text (15pp) read, Photos (14pp) viewed. Footprint Main edge 36.9m=121ft matches text 120ft face; GERS b7588293-5a54-4368-9dcb-e809161f7730.
Model: L footprint to 4-story wings, 15.2m-square 9-story tower at Main/First corner (50ft tower+70ft NW wing), concrete ashlar, marble base, arched 2-story base, canopy+eagle blocks, dark clustered piers, shaft window rows, arched 8th, smaller 9th, escutcheon band, stepped crown, flagpoles. Height 29.65m from text floor heights; Overture 9.27 rejected.
Render1: blank wing elevations, crown slab artifact, dark roof. Fixed: windows all wing edges, crown simplified, roof lightened.
Render2 vs photo: tower/wing/base massing and pier rhythm match historic photo. Gaps: SE ballroom extension at wing height; fire escape omitted; eagles abstracted.
Verdict: PUBLISHABLE.

### Independent review (iteration 3, 2026-12-27; reviewer did not sculpt)
Re-read cache Text, viewed Photos, render2, script and metadata.
Largest discrepancy: Wings read as 3 stories (only two upper window rows over ground base) though text/photo give 4-story wings with three upper stories; tower shaft 9 evenly spaced and capital 11 windows lost text rhythms 2-1-3-1-2 / 3-2-5-2-3; crown read hollow.
Fix: Added third upper wing row (floors 2-4) on all wing elevations; regrouped shaft openings 2-1-3-1-2 and capital to 15 openings 3-2-5-2-3; added parapet ring walls + raised centre panels on Main/SE faces.
Render3 viewed: fix reads correctly at render scale; remaining painter-sort artifacts in the 2D preview (far-wall/roof triangles) are preview artifacts, not added geometry. Gaps/held status in metadata unchanged except as noted.
Verdict: PUBLISHABLE.
