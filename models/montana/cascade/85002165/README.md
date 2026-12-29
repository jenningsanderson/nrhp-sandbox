---
nrhp_ref: '85002165'
nrhp_refs_all:
- '85002165'
name: Roberts Building
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 520--526 Central Ave.
gers_id: a9310083-b1dd-40ac-89ad-c0fd6cdfbf92
status: finished
publishable: true
held_reason: null
lon: -111.2977018
lat: 47.5049446
eave_height_m: 6.5
total_height_m: 15.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002165
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85002165.py
model_file: models/montana/cascade/models-by-gers/a9310083-b1dd-40ac-89ad-c0fd6cdfbf92.gltf
index: models/montana/cascade/index.yaml
---

# 85002165 — Roberts Building

520--526 Central Ave., Great Falls, Cascade County, Montana.

Status **finished**. GERS `a9310083-b1dd-40ac-89ad-c0fd6cdfbf92`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85002165.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The four story Roberts Building
- 100 feet of frontage on Central Avenue and 150 feet on Sixth Street
- Built of strecher bond brick with cut stone detailing
- brick battlemented parapet with stone coping and recessed panels
- projecting stone cornice wraps fully along the east and north walls
- supported by paired, carved consoles

## Gaps

- West elevation unseen in photos: regular 11-bay fenestration inferred
- ROBERTS lettering represented as panel + block marks, no letter geometry
- Heights estimated: 4 stories + photo proportion; Overture 6.5m area-default rejected
- Ground-floor storefronts modeled in remodeled (photo-era) form, not 1917 original

## Judge / review summary

_No judge/review summary recorded in index.yaml._
