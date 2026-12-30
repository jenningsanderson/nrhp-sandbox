---
nrhp_ref: '16000604'
nrhp_refs_all:
- '16000604'
name: Vancouver Avenue First Baptist Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3138 N. Vancouver Ave.
gers_id: 3632e11d-f2b4-4a44-b8d6-07f1271cfe67
status: held
publishable: false
held_reason: 'merged footprint: church + parsonage + 1973 annex in one Overture polygon'
lon: -122.6676193
lat: 45.5458564
eave_height_m: 7.0
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000604
quality:
  verdict: held
  held_reason: 'merged footprint: church + parsonage + 1973 annex in one Overture polygon'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint bbox 37x29m/741m2 vs church documented 26x18m; east block is annex/parsonage
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **HELD — merged footprint (church + moved parsonage + 1973
    SE annex) | Verdict: **HELD preserved — merged footprint (church + 1958 addition + 1973 office; parsonage
    not in polygon) independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/16000604.py
model_file: models/oregon/multnomah/models-by-gers/3632e11d-f2b4-4a44-b8d6-07f1271cfe67.gltf
index: models/oregon/multnomah/index.yaml
---

# 16000604 — Vancouver Avenue First Baptist Church

3138 N. Vancouver Ave., Portland, Multnomah County, Oregon.

Status **held** — held: merged footprint: church + parsonage + 1973 annex in one Overture polygon. GERS `3632e11d-f2b4-4a44-b8d6-07f1271cfe67`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000604.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint bbox 37x29m/741m2 vs church documented 26x18m; east block is annex/parsonage

## Gaps

- HELD: footprint merges church + 1958 east addition + 1973 SE office in one polygon; parsonage (SW) is not in this polygon and is not massed
- South elevation partly obscured in sources; spire/parapet heights estimated from appendix photos

## Judge / review summary

Review verdicts: Verdict: **HELD — merged footprint (church + moved parsonage + 1973 SE annex) | Verdict: **HELD preserved — merged footprint (church + 1958 addition + 1973 office; parsonage not in polygon) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**16000604 — Vancouver Avenue First Baptist Church — REVIEW**

Verdict: **HELD — merged footprint (church + moved parsonage + 1973 SE annex)**
Script: `pipeline/manual/16000604.py` · Renders: render1, render2 (viewed)
Sources: Oregon SHPO record + Oregon Encyclopedia + substitute photo viewed. Nomination PDFs were NOT in `conflation/oregon/cache/` and NPS was not fetched per instruction; substitute sources are labelled in metadata materials. No claim of nomination photo review.

### Evidence used
1909 85x60ft Gothic; 1956-57 brick facade, tan/cedar upper panels; twin west spires; white cross; Povey pointed stained glass; raised west entry/stair; red south awnings

### Iterations (render vs substitute photo)
Render1: annex roof read hollow, spires short, awnings buried. Fix: annex roof slab, spires to 15.6m, awnings pushed out. Render2: west front/cross/tan gable + south pointed windows match photo; second spire occluded at this azimuth (geometry present); painter-sort shows annex interior walls through roof slab (renderer artifact).

### Gaps / held reason
Nomination cache ABSENT, NPS not fetched — nomination NOT read/photo-reviewed. Annex height/roof, north elevation unverified. Footprint bbox 37x29m vs church 26x18m.

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **HELD preserved — merged footprint (church + 1958 addition + 1973 office; parsonage not in polygon)**
Sources now in cache: Nomination Text Sec.7 read; Text-appendix photos pp.119-125 viewed; Photos.pdf NOT digitized (.bad = 'Unknown Asset' placeholder, labelled substitute). This supersedes the sculptor's cache-absent/substitute-only claim above.
Render2 viewed vs nomination; largest discrepancies fixed, script rerun as iteration 3, render3 viewed:
- Brick corrected red-brown -> blond, upper ochre; towers brick to 7.6m with short ochre upper
- Oversized dark spires (15.6m) replaced with small differing green-patina spires (S 12.5 / N 13.4)
- Shaped/stepped gable parapets added W + N/S cross-gables with large Povey lancets; cross enlarged
- Per-window red awnings removed (awnings only at doors); side windows regrouped as Povey flankers + N ground row
- East flat-roof annex split: 1958 brick gable-on-hip addition (N, tall 5-part windows, NE elevator) + 1973 tan-siding truncated-hip office (S)
Remaining gaps: Parsonage SW absent from polygon, not massed; south elevation partly obscured; heights estimated from appendix photos.
