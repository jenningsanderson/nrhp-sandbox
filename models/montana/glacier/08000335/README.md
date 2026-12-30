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
lon: -113.43994789999999
lat: 48.74924979200006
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
