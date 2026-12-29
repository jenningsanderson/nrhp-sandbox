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
lon: -110.667292
lat: 47.817261
eave_height_m: 3.9
total_height_m: 9.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002407.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002407.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002407
  review: pipeline/manual-review/80002407-REVIEW.md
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

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/80002407-REVIEW.md`._
