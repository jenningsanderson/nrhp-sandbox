---
nrhp_ref: '100011838'
nrhp_refs_all:
- '100011838'
name: Mingus Park Community Building
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 850 W Park Roadway (previously 910 W Park Roadway)
gers_id: d5998155-6fe3-4b88-8679-697e8e430018
status: finished
publishable: true
held_reason: null
lon: -124.22755557272727
lat: 43.37336000909091
eave_height_m: 3.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011838.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011838.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011838
  review: pipeline/manual-review/100011838-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: NPS pdfhost file absent; substitute Oregon SHPO nomination PDF (same nomination)
    cached as Text, photos embedded therein
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/100011838.py
model_file: models/oregon/coos/models-by-gers/d5998155-6fe3-4b88-8679-697e8e430018.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.22755557272727
  lat: 43.37336000909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000008d1315608e0e5fc0561234c1cbaf454081d5ecdc8f0e5fc03e5a9c31ccaf4540ce6f9868900e5fc0f631d582cdaf45404bd3fb21910e5fc0c1c2eee0ccaf4540e63b9dd0900e5fc021e5cc1bccaf4540d9bbf550910e5fc0162f1686c8af4540e59425df910e5fc046297c11c8af4540688de66d910e5fc0887a66eec6af454045d1a865900e5fc01d4eaac7c7af4540dbc4c9fd8e0e5fc04743215dc7af45408d1315608e0e5fc0561234c1cbaf4540
  bbox:
  - -124.2276533
  - 43.3732584
  - -124.2274399
  - 43.3734592
  index_anchor_offset_m: 2.13
---

# 100011838 — Mingus Park Community Building

850 W Park Roadway (previously 910 W Park Roadway), Coos Bay, Coos County, Oregon.

Status **finished**. GERS `d5998155-6fe3-4b88-8679-697e8e430018`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011838.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

NPS pdfhost file absent; substitute Oregon SHPO nomination PDF (same nomination) cached as Text, photos embedded therein

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
