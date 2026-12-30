---
nrhp_ref: '80002410'
nrhp_refs_all:
- '80002410'
name: Lonetree
state: montana
county: Chouteau
county_slug: chouteau
city: Geraldine
address: S of Geraldine
gers_id: b1b182d8-0f33-4bc8-a6eb-53faacdc4cd7
status: finished
publishable: true
held_reason: null
lon: -110.29024704000001
lat: 47.54382234
eave_height_m: 3.0
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002410.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002410.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002410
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
source_script: pipeline/manual/80002410.py
model_file: models/montana/chouteau/models-by-gers/b1b182d8-0f33-4bc8-a6eb-53faacdc4cd7.gltf
index: models/montana/chouteau/index.yaml
anchor:
  lon: -110.29024704000001
  lat: 47.54382234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1.json
  footprint_wkb_hex: 0103000000010000000500000055a3570394925bc044d14dac9dc5474055e5d6ff94925bc0da0c26b49bc54740bbe4c97f92925bc00bb19f6a99c54740bca24a8391925bc07575c7629bc5474055a3570394925bc044d14dac9dc54740
  bbox:
  - -110.2903442
  - 47.5437444
  - -110.2901314
  - 47.5438743
  index_anchor_offset_m: 1.62
---

# 80002410 — Lonetree

S of Geraldine, Geraldine, Chouteau County, Montana.

Status **finished**. GERS `b1b182d8-0f33-4bc8-a6eb-53faacdc4cd7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002410.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- 6 other contributing resources (cabin, spring house, dugout, barn, feed sheds, corral) not modeled; main house only
- Dormer/chimney positions approximate from text/photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80002410 Lonetree — REVIEW (Rosebud/Chouteau churn 2026-12-28)**

Match: matched GERS b1b182d8-0f33-4bc8-a6eb-53faacdc4cd7 assumptive=True tier B distanceM 34.2 areaM2 111.8
Evidence: Nearest 1a68b677 (18.2m, 61m2) rejected as main house: cabin-scale; main 26x40ft+porch ~115m2; Reassigned b1b182d8 (34.2m, 111.8m2, contains 4890 Lonetree Stage Road point) S end of N cluster: main house with cabin/spring N of it per text layout; 88349361 (180.8m2 S) rejected: barn/feed-shed cluster S; aaca17e0 NW rejected: two-room cabin/spring cluster

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002410.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002410.pdf (cache conflation/rosebud-chouteau-churn/cache/80002410-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 initial bespoke sculpt rooted in latest-Overture footprint, compared vs nomination photos
- render2 judge fixes: Ingomar steeper hips/taller tower; Engine smaller bell tower/door+dormer reposition; Grand Union denser windows; Lonetree SE gable windows; BLE/Pumping unchanged (passed)
- render3 same-agent critical judge re-render, no further change

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 4, 'footprintFit': 3.5} mean 3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- 6 other contributing resources (cabin, spring house, dugout, barn, feed sheds, corral) not modeled; main house only
- Dormer/chimney positions approximate from text/photos

Result: finished models/montana/chouteau/models-by-gers/b1b182d8-0f33-4bc8-a6eb-53faacdc4cd7.gltf bytes=56906 sha256=939494abd08c7af68af211abd9af16c53051e8fa855edf6c1f5cb11d37f9ca61
