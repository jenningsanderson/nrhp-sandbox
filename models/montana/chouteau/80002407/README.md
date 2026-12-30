---
nrhp_ref: '80002407'
nrhp_refs_all:
- '80002407'
name: Fort Benton Engine House
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: Front and 15th Sts.
gers_id: a1dcaef5-8ae3-480e-bd4e-98c1930a1e45
status: finished
publishable: true
held_reason: null
lon: -110.66731053043478
lat: 47.817258356521734
eave_height_m: 3.9
total_height_m: 9.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002407.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002407.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002407
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002407.py
model_file: models/montana/chouteau/models-by-gers/a1dcaef5-8ae3-480e-bd4e-98c1930a1e45.gltf
index: models/montana/chouteau/index.yaml
anchor:
  lon: -110.66731053043478
  lat: 47.817258356521734
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000017000000eb63f492b5aa5bc056fabfd99ce84740fcb7dcaab5aa5bc0f19073ac9ce847401a5bbee4b5aa5bc003441c469ce847401a5822abb6aa5bc0ec3598e19ae8474025a71bcdb6aa5bc07b945ba49ae84740b46103d8b6aa5bc0879e39909ae84740cca3d1d3b6aa5bc09fe0078c9ae84740f6f46cb1b6aa5bc0c931a3699ae847400e7ff21cb6aa5bc0e1bb28d599e8474032fc4c62b5aa5bc0a619411999e8474097f26b35b5aa5bc00bb19f6a99e84740e578aae8b4aa5bc0646c32f499e8474098f5076fb4aa5bc022bf23cf9ae84740bcce86fcb3aa5bc027d87f9d9be847406ea708cbb3aa5bc0c82b6bf69be8474057db0363b3aa5bc003ce52b29ce8474075af93fab2aa5bc03e703a6e9de847409e9ed21cb4aa5bc0fc1e50919ee84740f7144a70b4aa5bc08b355ce49ee847404a41b797b4aa5bc0b558e59d9ee8474026231dd4b4aa5bc0200fd8309ee84740f10cbf40b5aa5bc015f18c6c9de84740eb63f492b5aa5bc056fabfd99ce84740
  bbox:
  - -110.6674099
  - 47.8171722
  - -110.667174
  - 47.817349
  index_anchor_offset_m: 1.42
---

# 80002407 — Fort Benton Engine House

Front and 15th Sts., Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `a1dcaef5-8ae3-480e-bd4e-98c1930a1e45`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002407.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint irregular/widening NE, larger than 22x60ft+addition; footprint-fit judge 2.5/5 borderline pass, not held
- Bell tower per nomination text absent in 1979 photos; modeled, flagged
- Rear addition merged in footprint, not separately articulated

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80002407 Fort Benton Engine House — REVIEW (Rosebud/Chouteau churn 2026-12-28)**

Match: matched GERS a1dcaef5-8ae3-480e-bd4e-98c1930a1e45 assumptive=True tier B distanceM 437.4 areaM2 152.5
Evidence: Nearest 903ad8af/2dc146af ML squares (14.8/32m) rejected: NRHP point at Fort Benton Bridge E of levee, not Front & 15th building; Reassigned a1dcaef5 (152.5m2, named Fort Benton Chamber Of Commerce in latest Overture, 1421 Front St): Old Engine House houses Chamber Visitor Center (chamber brochure/search 2026-12-28), 22x60ft+rear addition ~133m2 vs 152.5 irregular footprint; fc04a6b4 Wake Cup 1500 Front / b0ccd476 Benton Pharmacy (already Masonic 80002408 GERS) rejected: named other Front St buildings

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002407.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002407.pdf (cache conflation/rosebud-chouteau-churn/cache/80002407-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 initial bespoke sculpt rooted in latest-Overture footprint, compared vs nomination photos
- render2 judge fixes: Ingomar steeper hips/taller tower; Engine smaller bell tower/door+dormer reposition; Grand Union denser windows; Lonetree SE gable windows; BLE/Pumping unchanged (passed)
- render3 same-agent critical judge re-render, no further change

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3, 'features': 3.5, 'materials': 4, 'footprintFit': 2.5} mean 3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Footprint irregular/widening NE, larger than 22x60ft+addition; footprint-fit judge 2.5/5 borderline pass, not held
- Bell tower per nomination text absent in 1979 photos; modeled, flagged
- Rear addition merged in footprint, not separately articulated

Result: finished models/montana/chouteau/models-by-gers/a1dcaef5-8ae3-480e-bd4e-98c1930a1e45.gltf bytes=51084 sha256=3ceb330eaf06bcf929696cad9c71e5f125db765edce37e8104cec6de8c30f7f9
