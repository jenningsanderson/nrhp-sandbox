---
nrhp_ref: '80002418'
nrhp_refs_all:
- '80002418'
name: Sacajawea Hotel
state: montana
county: Gallatin
county_slug: gallatin
city: Three Forks
address: 5 Main St.
gers_id: c1b9c595-1dcb-43cb-9d2f-fb5d148186c9
status: finished
publishable: true
held_reason: null
lon: -111.551768
lat: 45.895344336363635
eave_height_m: 7.39
total_height_m: 10.59
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002418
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
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002418.py
model_file: models/montana/gallatin/models-by-gers/c1b9c595-1dcb-43cb-9d2f-fb5d148186c9.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.551768
  lat: 45.895344336363635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/gallatin-churn/phase1.json
  footprint_wkb_hex: 0103000000010000000b000000eaae91c94ee35bc0ea0f83af9ef24640ecf7c43a55e35bc09d4429c69ef246404b2e104e55e35bc03ce5870096f24640386cb64d4ce35bc0b9347ee195f2464050ae84494ce35bc0419c871398f246401f662fdb4ee35bc0a6d7c11c98f24640cc67d4d74ee35bc0465387269af246403b2bb35252e35bc06acd45329af246401dcdec4e52e35bc02dc3c9479cf246409ccc2ece4ee35bc07589343b9cf24640eaae91c94ee35bc0ea0f83af9ef24640
  bbox:
  - -111.5520816
  - 45.895199
  - -111.5515312
  - 45.8954704
  index_anchor_offset_m: 17.23
---

# 80002418 — Sacajawea Hotel

5 Main St., Three Forks, Gallatin County, Montana.

Status **finished**. GERS `c1b9c595-1dcb-43cb-9d2f-fb5d148186c9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002418.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- combination formed a "U" shaped plan
- integrated into a 2 1/2 story main lobby building
- gable roofed buildings and lapped wood siding with a wrap-around porch veranda
- palladian windows on the gable ends of the main building
- veranda is supported by groups of paired doric columns spaced approximately fourteen feet apart
- columns frame the centralized front entrance which has a gabled pediment

## Gaps

- Text veranda compass ("east and north sides") conflicts with photo captions (Main St west p.1, Ash St south p.5) and address points; captions followed, veranda on west front with end returns.
- Main west wall inset 2.6m so veranda sits within footprint outline; if OSM outline is wall-only, veranda depth is inside the true wall line. North portico projects ~2m beyond footprint north edge.
- Wing/kitchen heights and courtyard fenestration are photo/text estimates; lobby interiors pp.11,13,15 not modeled. HOTEL sign blank panel, no lettering; screened veranda section simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
