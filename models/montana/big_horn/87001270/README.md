---
nrhp_ref: '87001270'
nrhp_refs_all:
- '87001270'
name: Baldwin House
state: montana
county: Big Horn
county_slug: big_horn
city: Lodge Grass
address: 25 Third Ave.
gers_id: 7c626859-6c67-4205-8202-447f54059ce2
status: held
publishable: false
held_reason: Footprint 4.2x20.6m thin merged polygon vs two-story jerkinhead house ~7-8m wide in nomination
  photos; identity plausible (123/117 3rd Ave sequence) but footprint-fit 2/5, sculpted model held from
  manifest pending footprint split/rematch in latest Overture.
lon: null
lat: null
eave_height_m: 5.7
total_height_m: 8.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001270.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001270.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001270
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: Footprint 4.2x20.6m thin merged polygon vs two-story jerkinhead house ~7-8m wide in nomination
    photos; identity plausible (123/117 3rd Ave sequence) but footprint-fit 2/5, sculpted model held from
    manifest pending footprint split/rematch in latest Overture.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001270.py
model_file: models/montana/big_horn/models-by-gers/7c626859-6c67-4205-8202-447f54059ce2.gltf
index: models/montana/big_horn/index.yaml
---

# 87001270 — Baldwin House

25 Third Ave., Lodge Grass, Big Horn County, Montana.

Status **held** — held: Footprint 4.2x20.6m thin merged polygon vs two-story jerkinhead house ~7-8m wide in nomination photos; identity plausible (123/117 3rd Ave sequence) but footprint-fit 2/5, sculpted model held from manifest pending footprint split/rematch in latest Overture.. GERS `7c626859-6c67-4205-8202-447f54059ce2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001270.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001270 Baldwin House — REVIEW (Tier C batch C 2026-12-28)**

Match: matched GERS 7c626859-6c67-4205-8202-447f54059ce2 assumptive=True tier C distanceM 39.62
Evidence: Nearest 7c626859 (39.6m, 87.3m2, thin 4.2x20.6m N-S) between 123 and 117 3rd Avenue points (25 Third renumbered): identity plausible as merged main+sunroom+rear addition, BUT footprint width 4.2m vs photo house width ~7-8m; judge footprint-fit 2/5 <2.5, demoted held pending footprint split/rematch, model sculpted but not publishable

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001270.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001270.pdf (cache conflation/montana-tierc-batchc/cache/87001270-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 3, 'features': 3, 'materials': 3.5, 'footprintFit': 2} mean 2.9. Footprint-fit >=2.5 required to publish.

### Gaps
- HELD footprint-fit 2/5: thin ML polygon cannot contain photo house width
- Sunroom/rear addition zones inferred inside merged polygon

Result: held — Footprint 4.2x20.6m thin merged polygon vs two-story jerkinhead house ~7-8m wide in nomination photos; identity plausible (123/117 3rd Ave sequence) but footprint-fit 2/5, sculpted model held from manifest pending footprint split/rematch in latest Overture.
