---
nrhp_ref: '80002404'
nrhp_refs_all:
- '80002404'
name: Chouteau County Courthouse
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: 1308 Franklin St.
gers_id: 0e8a2d76-b328-45ff-8aa0-5c389cf099c1
status: finished
publishable: true
held_reason: null
lon: -110.671618
lat: 47.817644
eave_height_m: 9.4
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002404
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
source_script: pipeline/manual/80002404.py
model_file: models/montana/chouteau/models-by-gers/0e8a2d76-b328-45ff-8aa0-5c389cf099c1.gltf
index: models/montana/chouteau/index.yaml
---

# 80002404 — Chouteau County Courthouse

1308 Franklin St., Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `0e8a2d76-b328-45ff-8aa0-5c389cf099c1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002404.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Polygon merges 62x88ft main + rear addition; roof slab longer than main block
- Tower dome pyramidal approximation, 1884 pediment not lettered
- Colours from B/W photos + brick text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80002404 Chouteau County Courthouse — REVIEW (Tier C tranche5 east/north 2026-12-28)**

Match: matched GERS 0e8a2d76-b328-45ff-8aa0-5c389cf099c1 assumptive=True tier C distanceM 441.1
Evidence: Nearest Front St candidates 117-157m (River Market 2d0b854f, Chamber a1dcaef5 claimed Engine House, Capital Theatre, Governor's Keep) rejected named other buildings; NRHP point offset ~440m E of 1308 Franklin St; Reassigned named 0e8a2d76 'Chouteau County Courthouse' (441m, 695.5m2, rotated grid polygon main+rear addition merged); places Chouteau County Clerk of Court + MSU Extension at 1308 Franklin St at building. Assumptive: polygon merges main+addition, tower/bay positions inferred

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002404.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002404.pdf (cache conflation/tierc-t5/cache/80002404-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: tower/dormer/garage/gable/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Polygon merges 62x88ft main + rear addition; roof slab longer than main block
- Tower dome pyramidal approximation, 1884 pediment not lettered
- Colours from B/W photos + brick text

Result: finished models/montana/chouteau/models-by-gers/0e8a2d76-b328-45ff-8aa0-5c389cf099c1.gltf bytes=163551 sha256=1b88924bf817b7f6935610a2af7e60583f4da03eebbc6d6a13ea660911606701
