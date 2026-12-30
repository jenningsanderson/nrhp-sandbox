---
nrhp_ref: 08000335
nrhp_refs_all:
- 08000335
name: Saint Mary Visitor Center, Entrance Station and Checking Stations
state: montana
county: Glacier
county_slug: glacier
city: Saint Mary
address: Going-to-the-Sun Rd., 5 mi.E. of US 89
gers_id: 46612973-92c0-48e3-a488-66043caebac2
status: finished
publishable: true
held_reason: null
lon: -113.43904374
lat: 48.747273456
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000335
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
source_script: pipeline/manual/08000335.py
model_file: models/montana/glacier/models-by-gers/46612973-92c0-48e3-a488-66043caebac2.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.43904374
  lat: 48.747273456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t1/phase1.json
  footprint_wkb_hex: 010300000001000000190000007cf6b75f195c5cc07f11d9ac9f5f4840175cbdd4195c5cc08ab95adda05f48403b7df3d1185c5cc083dc4598a25f48404d47a57d185c5cc083948e28a35f4840a66494c2175c5cc02478e860a25f48404ec642be155c5cc07093f6aba55f48401ec940f9165c5cc0630d17b9a75f4840fb7f304b165c5cc0c7702b73a95f4840484e266e155c5cc04fd834a5ab5f4840b32f8feb155c5cc073c8bc44ab5f4840ca3d1350175c5cc0cbbf9657ae5f4840a0bbc914185c5cc017e1dc15b05f4840ac0727fd185c5cc0d6390664af5f4840a544b7031a5c5cc0c90f4bb9b15f48400904f0051c5c5cc040d01b38b15f48400915c1a41d5c5cc05f09a4c4ae5f4840b767f1bd1a5c5cc02723788da75f48404533aa671c5c5cc0d5867945a65f48400b838d46195c5cc04d0b033ba35f484058d581621a5c5cc0dd6ffe70a15f48405d1cf0541b5c5cc0a10f96b1a15f4840510f762f1c5c5cc05b21510da05f48408de5a7821b5c5cc002243f879e5f48409fb2f5671a5c5cc026e6b4029e5f48407cf6b75f195c5cc07f11d9ac9f5f4840
  bbox:
  - -113.4393093
  - 48.7470096
  - -113.438808
  - 48.7476112
  index_anchor_offset_m: 228.32
---

# 08000335 — Saint Mary Visitor Center, Entrance Station and Checking Stations

Going-to-the-Sun Rd., 5 mi.E. of US 89, Saint Mary, Glacier County, Montana.

Status **finished**. GERS `46612973-92c0-48e3-a488-66043caebac2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000335.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Photos not digitized; form from Section 7 text only
- Entrance/checking stations not modeled
- Roof sweep simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08000335 Saint Mary Visitor Center, Entrance Station and Checking Stations — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS 46612973-92c0-48e3-a488-66043caebac2 assumptive=True tier C distanceM 191.76
Evidence: 46612973 (191.8m, 1228.4m2) named Saint Mary Visitor Center, contains 48/50 Going To The Sun Road + St Mary VC places, accepted; 6cc8f7ae Entrance Station (254.6m) rejected for VC entry: separate contributing building, not modeled; campground/maintenance candidates rejected by name/address

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000335.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000335.pdf (cache conflation/tierc-t1/cache/08000335-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 3, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3.5} mean 3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Photos not digitized; form from Section 7 text only
- Entrance/checking stations not modeled
- Roof sweep simplified

Result: finished models/montana/glacier/models-by-gers/46612973-92c0-48e3-a488-66043caebac2.gltf bytes=72686 sha256=ea744b8df3e2daf1ddeb3b033adfc42931fb3719c4c5d2e9b8642565a3624696
