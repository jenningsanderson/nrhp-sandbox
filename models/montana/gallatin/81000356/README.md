---
nrhp_ref: '81000356'
nrhp_refs_all:
- '81000356'
name: Cottonwood School
state: montana
county: Gallatin
county_slug: gallatin
city: Gallatin Gateway
address: SE of Gallatin Gateway
gers_id: f4a42f41-0ba5-466f-9c07-4597d85349bf
status: held
publishable: false
held_reason: Footprint f4a42f41 518.5m2 merged/expanded bar vs one-room 1922 school + 1965 addition in
  nomination photo; identity plausible (55m, 7777 Chapman Rd) but footprint-fit 2/5, sculpted model held
  from manifest pending footprint split/rematch.
lon: null
lat: null
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000356
quality:
  verdict: held-unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Held status with held_reason recorded; no judge verdict or rubric scores recorded, sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: Footprint f4a42f41 518.5m2 merged/expanded bar vs one-room 1922 school + 1965 addition
    in nomination photo; identity plausible (55m, 7777 Chapman Rd) but footprint-fit 2/5, sculpted model
    held from manifest pending footprint split/rematch.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/81000356.py
model_file: models/montana/gallatin/models-by-gers/f4a42f41-0ba5-466f-9c07-4597d85349bf.gltf
index: models/montana/gallatin/index.yaml
---

# 81000356 — Cottonwood School

SE of Gallatin Gateway, Gallatin Gateway, Gallatin County, Montana.

Status **held** — held: Footprint f4a42f41 518.5m2 merged/expanded bar vs one-room 1922 school + 1965 addition in nomination photo; identity plausible (55m, 7777 Chapman Rd) but footprint-fit 2/5, sculpted model held from manifest pending footprint split/rematch.. GERS `f4a42f41-0ba5-466f-9c07-4597d85349bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000356.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000356 Cottonwood School — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)**

Match: matched GERS f4a42f41-0ba5-466f-9c07-4597d85349bf assumptive=True tier C distanceM 55.0
Evidence: Nearest f4a42f41 (55m, contains 7777 Chapman Rd) identity plausible BUT 518.5m2 29.7x40.6 merged/expanded bar >> historic main+1965 addition in photo; judge footprint-fit 2/5 <2.5, sculpted model HELD; 2ef05c75 (130m, 236.6m2, Gooch Hill Rd addresses) rejected: no school name/address convergence

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000356.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000356.pdf (cache conflation/tierc-t2/cache/81000356-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 2.5, 'openingsBays': 3, 'features': 3, 'materials': 3.5, 'footprintFit': 2} mean 2.8. Footprint-fit >=2.5 required to publish.

### Gaps
- HELD footprint-fit 2/5: merged/expanded polygon cannot root 1922 form
- Needs footprint split (historic core vs later expansion) or field verification

Result: held — Footprint f4a42f41 518.5m2 merged/expanded bar vs one-room 1922 school + 1965 addition in nomination photo; identity plausible (55m, 7777 Chapman Rd) but footprint-fit 2/5, sculpted model held from manifest pending footprint split/rematch.
