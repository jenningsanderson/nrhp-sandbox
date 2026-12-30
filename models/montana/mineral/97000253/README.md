---
nrhp_ref: '97000253'
nrhp_refs_all:
- '97000253'
name: Superior School
state: montana
county: Mineral
county_slug: mineral
city: Superior
address: River Rd., approximately .25 mi N of US 10
gers_id: ea16349d-f215-428b-a0e4-2ee1abc7eb04
status: finished
publishable: true
held_reason: null
lon: -114.89027107199999
lat: 47.194955712
eave_height_m: 7.6
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000253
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
source_script: pipeline/manual/97000253.py
model_file: models/montana/mineral/models-by-gers/ea16349d-f215-428b-a0e4-2ee1abc7eb04.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -114.89027107199999
  lat: 47.194955712
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t3/phase1b.json
  footprint_wkb_hex: 0103000000010000001900000037925f9afdb85cc0b10b5064f7984740d7135d17feb85cc0a738b302e89847403e6f74dffbb85cc0fa08fce1e79847400eebd7e7fbb85cc0bf0af0dde69847401cd94b09f7b85cc02beff494e6984740b76fffdbf6b85cc058a3682fec9847406e5809ccf9b85cc0284dde5bec98474003d3c496f9b85cc084c76deaf2984740b638190bf9b85cc0b34b0ae2f2984740e6d3be14f9b85cc013e4b1b0f1984740ec7f25fcf7b85cc007acc1a0f19847408d49dae8f7b85cc0487b7203f4984740c8ff2e7df9b85cc08f6fef1af4984740ec4bdb64f9b85cc00bb37515f79847406ef9484afab85cc058ace122f7984740a482d437fab85cc0aa8a5f67f9984740dc4b1aa3f5b85cc0fe2c9622f9984740cae02879f5b85cc054d68052fe984740bbdbab45fab85cc0bf72ce99fe98474056a0713cfab85cc0e8610dbcff9847400da0843efdb85cc04dcb59e9ff98474055c2137afdb85cc0f86f5e9cf898474067a66a71fcb85cc0ec376e8cf89847409741107bfcb85cc010148953f798474037925f9afdb85cc0b10b5064f7984740
  bbox:
  - -114.8905085
  - 47.1945368
  - -114.8899825
  - 47.1953098
  index_anchor_offset_m: 12.79
---

# 97000253 — Superior School

River Rd., approximately .25 mi N of US 10, Superior, Mineral County, Montana.

Status **finished**. GERS `ea16349d-f215-428b-a0e4-2ee1abc7eb04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000253.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Merged complex footprint; main/gym/1947 zones simplified to single hip mass + tower/dormers
- Web lon corrected -114.89012, queue lon retained in metadata
- Boiler house not separately modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000253 Superior School — REVIEW (Tier C tranche 3 WEST 2026-12-28)**

Match: matched GERS ea16349d-f215-428b-a0e4-2ee1abc7eb04 assumptive=True tier N distanceM 7.1
Evidence: Queue point lon -108.89012 is digit error (empty envelope, 0 buildings); corrected lon -114.89012 (River Street Superior, lat unchanged) envelope: ea16349d (7m,2131m2 complex, contains 100/150 River Street) accepted, identity certain; e198e584 (31m,633m2,105 Cedar/116 2nd Ave E) and River St houses W rejected addressed neighbours; footprint is merged main+1925 gym+1947 addition complex, footprint-fit 3/5 labelled, zones simplified

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000253.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000253.pdf (cache conflation/tierc-t3/cache/97000253-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Merged complex footprint; main/gym/1947 zones simplified to single hip mass + tower/dormers
- Web lon corrected -114.89012, queue lon retained in metadata
- Boiler house not separately modeled

Result: finished models/montana/mineral/models-by-gers/ea16349d-f215-428b-a0e4-2ee1abc7eb04.gltf bytes=173869 sha256=36f30963ff52b9c3fad11cb72e4ddaa80fcb2d2b12a09fe0b2aab56c6e118ae8
