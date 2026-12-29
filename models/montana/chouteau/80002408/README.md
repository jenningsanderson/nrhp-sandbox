---
nrhp_ref: '80002408'
nrhp_refs_all:
- '80002408'
name: Masonic Building
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: 1418 Front St.
gers_id: b0ccd476-8edd-455e-8405-65d1dc51f555
status: finished
publishable: true
held_reason: null
lon: -110.6680459
lat: 47.817389
eave_height_m: 3.2
total_height_m: 9.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002408
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002408.py
model_file: models/montana/chouteau/models-by-gers/b0ccd476-8edd-455e-8405-65d1dc51f555.gltf
index: models/montana/chouteau/index.yaml
---

# 80002408 — Masonic Building

1418 Front St., Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `b0ccd476-8edd-455e-8405-65d1dc51f555`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002408.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story commercial structure built of soft local brick, 30 ft. x 100 ft. long and 30 feet high
- lower front altered: two large display windows, angled windows joining inset door, entry covered by second story
- second story unaltered, cut granite lintels straight bottom fan top over four bays double-sashed; top facade corbelled, raised corner pillars above cornice; cornerstone 1882
- rear wall three bays second story, one first with door; rear addition 12 feet long, full width, one-and-one-half stories, different brick

## Gaps

- MAJOR FOOTPRINT MISMATCH: Overture polygon merged block 32.1x20.1m, provisional match NRHP point 421.9m away; model inferred 9.1m-wide south segment depth 29.8m, front SE edge; coordinator review before manifest merge.
- Sign/cornerstone blank, no lettering. North party-wall fenestration unknown, modeled blank.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
