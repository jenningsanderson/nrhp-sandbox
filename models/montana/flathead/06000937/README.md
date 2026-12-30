---
nrhp_ref: 06000937
nrhp_refs_all:
- 06000937
name: Bruyer Granary
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 1355 Whitefish Stage Rd.
gers_id: c5d43719-d47c-4e6c-9a90-d873b12a6955
status: finished
publishable: true
held_reason: null
lon: -114.30720020000001
lat: 48.228151000000004
eave_height_m: 5.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000937.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000937.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000937
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/06000937.py
model_file: models/montana/flathead/models-by-gers/c5d43719-d47c-4e6c-9a90-d873b12a6955.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.30720020000001
  lat: 48.228151000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000b519a721aa935cc0ce6dc2bd321d4840630d17b9a7935cc0ce6dc2bd321d4840630d17b9a7935cc032cb9e04361d4840b519a721aa935cc032cb9e04361d4840b519a721aa935cc0ce6dc2bd321d4840
  bbox:
  - -114.307259
  - 48.228111
  - -114.307112
  - 48.228211
  index_anchor_offset_m: 1.55
---

# 06000937 — Bruyer Granary

1355 Whitefish Stage Rd., Kalispell, Flathead County, Montana.

Status **finished**. GERS `c5d43719-d47c-4e6c-9a90-d873b12a6955`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000937.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- tall, two-story, square building constructed of stacked two-by fours
- pyramidal roof is pierced by a large, pyramid-roofed cupola
- cedar shake roofs feature wide boxed eaves
- single, modern, six-over-six light double-hung window centered on each side [of cupola]
- belt course defines the junction between the first and second stories
- Green paint highlights the milled lumber trim

## Gaps

- Photos PDF is NPS not-digitized placeholder (p.1 viewed); Text PDF has no building photo (family photos + 2004 aerial only) - sculpted from text + aerial + square OSM footprint, labeled text-only
- Heights estimated tall-granary proportion (eave 7.8, cupola cap 13.5); manifest area-default 5.0/9.8 rejected
- 'A.D. 1909' frieze lettering represented by plaque only, no text geometry
- Second-story wall windows: none described in text, none modeled except cupola

## Judge / review summary

_No judge/review summary recorded in index.yaml._
