---
nrhp_ref: '15000815'
nrhp_refs_all:
- '15000815'
name: First National Bank of Ekalaka and Rickard Hardware Store Building
state: montana
county: Carter
county_slug: carter
city: Ekalaka
address: 103 & 105 N. Main St.
gers_id: b1a01b05-cb7c-4f76-9ed9-07c0d90a1024
status: finished
publishable: true
held_reason: null
lon: -104.5484648
lat: 45.8904255
eave_height_m: 5.0
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000815.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000815.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000815
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/15000815.py
model_file: models/montana/carter/models-by-gers/b1a01b05-cb7c-4f76-9ed9-07c0d90a1024.gltf
index: models/montana/carter/index.yaml
---

# 15000815 — First National Bank of Ekalaka and Rickard Hardware Store Building

103 & 105 N. Main St., Ekalaka, Carter County, Montana.

Status **finished**. GERS `b1a01b05-cb7c-4f76-9ed9-07c0d90a1024`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000815.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story building featuring Streamline Moderne style; faces southeast on Main Street; west half bank, east half hardware store
- structural clay tile block, white stucco, glass block and black ceramic tile; scored grid west + west two-thirds of south
- almost flat roof slight north pitch; parapet south/west/east, black paint parapet top; east storefront extends approximately twenty-four feet north
- three-bay facade, three broad recessed openings to approximately 3/4 building height, middle picture window off-center west, flanking entries, double row black tiles at bottom
- east recessed arcaded entry, canted plate-glass windows, shallow Moderne overhang curved corners + stainless steel band, transom four rows glass block
- west five tall windows 15 rows of 7 glass blocks, entry off-center north with flat metal awning on chains, four small vents; north main no fenestration

## Gaps

- NO PHOTO: Photos PDF is NPS placeholder 'not yet been digitized' (1p); sculpted from Section 7 text only, labeled. No render-vs-photo possible; renders checked against S7 elevation descriptions.
- Parapet height 4.3m estimated (openings 3/4 height over 2.2m doors); no Overture height.
- East canted entry recess cannot cut facade wall; plate glass brought to facade plane. Lettering TOWN/LIBRARY (historically BANK/HARDWARE) not modeled as text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
