---
nrhp_ref: 05000279
nrhp_refs_all:
- 05000279
name: LaPierre Barn
state: montana
county: Daniels
county_slug: daniels
city: Scobey
address: Approx. 3.5 mi. NW of Scobey on Tande Ranch Rd.
gers_id: d9896f9f-1d0f-466f-9b9b-d04f15424dba
status: held
publishable: false
held_reason: ML footprint d9896f9f 9.3x30.8m/285m2 is longitudinal split/partial vs 54x84ft (16.5x25.6m)
  gambrel barn; identity plausible (140 Tande Lane, LaPierre Barn place 45m E of NRHP point) but footprint-fit
  2/5, sculpted model held from manifest pending footprint redraw/rematch in latest Overture.
lon: null
lat: null
eave_height_m: 3.9
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000279
quality:
  verdict: held-unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Held status with held_reason recorded; no judge verdict or rubric scores recorded, sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: ML footprint d9896f9f 9.3x30.8m/285m2 is longitudinal split/partial vs 54x84ft (16.5x25.6m)
    gambrel barn; identity plausible (140 Tande Lane, LaPierre Barn place 45m E of NRHP point) but footprint-fit
    2/5, sculpted model held from manifest pending footprint redraw/rematch in latest Overture.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/05000279.py
model_file: models/montana/daniels/models-by-gers/d9896f9f-1d0f-466f-9b9b-d04f15424dba.gltf
index: models/montana/daniels/index.yaml
---

# 05000279 — LaPierre Barn

Approx. 3.5 mi. NW of Scobey on Tande Ranch Rd., Scobey, Daniels County, Montana.

Status **held** — held: ML footprint d9896f9f 9.3x30.8m/285m2 is longitudinal split/partial vs 54x84ft (16.5x25.6m) gambrel barn; identity plausible (140 Tande Lane, LaPierre Barn place 45m E of NRHP point) but footprint-fit 2/5, sculpted model held from manifest pending footprint redraw/rematch in latest Overture.. GERS `d9896f9f-1d0f-466f-9b9b-d04f15424dba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000279.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000279 LaPierre Barn — REVIEW (Tier C tranche5 east/north 2026-12-28)**

Match: matched GERS d9896f9f-1d0f-466f-9b9b-d04f15424dba assumptive=True tier C distanceM 96.6
Evidence: Candidate d9896f9f ML rectangle 9.3x30.8m/285m2 (97m SW, contains 140 Tande Lane) sculpted for judge: length fits 84ft N-S axis but width 9.3m vs 54ft/16.5m, longitudinal ML split/partial; footprint-fit 2/5 <2.5 demoted held; 6ad7f5c6 (65m, 120m2 diagonal) and 2e2035c2 (101m, 156m2) rejected split/ancillary fragments; place 'LaPierre Barn' 45m E of NRHP point has no footprint

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000279.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000279.pdf (cache conflation/tierc-t5/cache/05000279-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: tower/dormer/garage/gable/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3, 'features': 3.5, 'materials': 3.5, 'footprintFit': 2} mean 3.1. Footprint-fit >=2.5 required to publish.

### Gaps
- HELD footprint-fit 2/5: thin split polygon cannot contain 54ft width + E/N additions
- Ramps/addition volumes omitted on narrow polygon

Result: held — ML footprint d9896f9f 9.3x30.8m/285m2 is longitudinal split/partial vs 54x84ft (16.5x25.6m) gambrel barn; identity plausible (140 Tande Lane, LaPierre Barn place 45m E of NRHP point) but footprint-fit 2/5, sculpted model held from manifest pending footprint redraw/rematch in latest Overture.
