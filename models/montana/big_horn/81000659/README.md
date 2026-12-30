---
nrhp_ref: '81000659'
nrhp_refs_all:
- '81000659'
name: Lee Homestead
state: montana
county: Big Horn
county_slug: big_horn
city: Decker
address: NE of Decker
gers_id: c913ae55-41b3-4f6d-8ce9-6931e79cf087
status: finished
publishable: true
held_reason: null
lon: -106.76716409999999
lat: 45.13332722
eave_height_m: 5.4
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000659.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000659.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000659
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
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/81000659.py
model_file: models/montana/big_horn/models-by-gers/c913ae55-41b3-4f6d-8ce9-6931e79cf087.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -106.76716409999999
  lat: 45.13332722
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1.json
  footprint_wkb_hex: 010300000001000000050000004dd4772318b15ac0a35de04d129146408d19f2191ab15ac0d3c7d7f912914640fe5b6ed51ab15ac0db68a5b50e914640be16f4de18b15ac0abfead090e9146404dd4772318b15ac0a35de04d12914640
  bbox:
  - -106.7672628
  - 45.1332409
  - -106.7670983
  - 45.1333916
  index_anchor_offset_m: 173.04
---

# 81000659 — Lee Homestead

NE of Decker, Decker, Big Horn County, Montana.

Status **finished**. GERS `c913ae55-41b3-4f6d-8ce9-6931e79cf087`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000659.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Complex: outbuildings not modeled
- Cluster identity assumptive, verify field/OSM

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000659 Lee Homestead — REVIEW (Tier C tranche4 S/Central 2026-12-28)**

Match: matched GERS c913ae55-41b3-4f6d-8ce9-6931e79cf087 assumptive=True tier C distanceM 166.65
Evidence: c913ae55 OSM nearest cluster 167m SW 145m2 accepted assumptive main house; 35f941a9/92216685 ML duplicates/outbuildings in same cluster rejected for main entry

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000659.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000659.pdf (cache conflation/tierc-t4/cache/81000659-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3, 'features': 3, 'materials': 3.5, 'footprintFit': 3} mean 3.2. Footprint-fit >=2.5 required to publish.

### Gaps
- Complex: outbuildings not modeled
- Cluster identity assumptive, verify field/OSM

Result: finished models/montana/big_horn/models-by-gers/c913ae55-41b3-4f6d-8ce9-6931e79cf087.gltf bytes=53464 sha256=59d2b91188e2f20651a56a33e2688128eae8771e48ca35792a830fbe79354163
