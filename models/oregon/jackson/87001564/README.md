---
nrhp_ref: '87001564'
nrhp_refs_all:
- '87001564'
name: Ashland Oregon National Guard Armory
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 208 Oak St.
gers_id: 08829649-6a5c-466f-b91f-70ec54c0ae7b
status: finished
publishable: true
held_reason: null
lon: -122.71327313333333
lat: 42.198688077777774
eave_height_m: 7.6
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001564
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: publishable (held=false). | Verdict: publishable, held=false
    preserved (no demotion). independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001564.py
model_file: models/oregon/jackson/models-by-gers/08829649-6a5c-466f-b91f-70ec54c0ae7b.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71327313333333
  lat: 42.198688077777774
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000001f4ebbf39fad5ec02716f88a6e194540632420cba7ad5ec0ad437fb2731945403f90bc73a8ad5ec00767a66a7119454027d824e4a8ad5ec0ba3f2839711945401a6f8676a9ad5ec0a3795b446f1945400f208d54a9ad5ec027440aaf6e1945404af08634aaad5ec00a09bda36b194540061a225da2ad5ec084db357c661945401f4ebbf39fad5ec02716f88a6e194540
  bbox:
  - -122.7135135
  - 42.1984401
  - -122.7128877
  - 42.1988433
  index_anchor_offset_m: 7.85
---

# 87001564 — Ashland Oregon National Guard Armory

208 Oak St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `08829649-6a5c-466f-b91f-70ec54c0ae7b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001564.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Admin/drill-hall split placed at ~1/3 length from photos (text gives no dimension); vault rise estimated from photo vs 27m width; modern exterior stair omitted as non-historic; stucco colour inferred (B&W photos)

## Judge / review summary

Review verdicts: Verdict: publishable (held=false). | Verdict: publishable, held=false preserved (no demotion). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001564 Ashland Oregon National Guard Armory — manual review**

Sources: nomination Text+Photos from cache (read/viewed; historic + 1980s photos). Footprint 43x30m vs text 150x88.5ft — match defensible, publishable.
Model: Castellated stucco, dark basement base, battlemented corner towers, arched central pavilion w/ tripartite window + tile band over entry, west bays, buttressed drill hall w/ segmented vaulted roof, 2 ventilators, clerestory/arched tripartite windows, south arched entry, east loading door.
Render1 (AZ140): vault/admin read but facade hidden; admin slab overhung. Fix: AZ220 west facade, slab shrunk, west windows added, ventilators taller, vault segmented.
Render2 vs photo: facade/pavilion/battlements match; vault painter-sail artifact in 2D render only (geometry segmented barrel). Gaps: admin/drill split ~1/3 from photos, vault rise estimated, colour inferred B&W, modern stair omitted.
Verdict: publishable (held=false).

### Independent review (iteration 3)
Reviewer did not sculpt original. Re-read cached nomination Text, viewed cached Photos (first 3 photo pages), render2, script and metadata.
Largest discrepancy: Vault ridge/ventilators too tall vs photos (ridge ~2m over parapet; photo barely above) and pavilion pediment vs stepped/arched cap.
Fix: Lowered vault rise 2.35->1.35m (ridge 8.9m), ventilators/caps to 9.85m total, replaced pediment triangle with stepped pavilion cap + corner merlons. Reran script with render3 and viewed render3.
Render3: facade/pavilion/battlements read; vault sail is 2D painter artifact (segmented barrel geometry behind admin). Remaining: admin/drill split and vault rise estimated, colour B&W-inferred.
Verdict: publishable, held=false preserved (no demotion).
