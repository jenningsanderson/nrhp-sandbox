---
nrhp_ref: '80003311'
nrhp_refs_all:
- '80003311'
name: McCann, Thomas, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 440 NW Congress St.
gers_id: 4e457d6d-8929-46af-84bd-84854419e5ef
status: finished
publishable: true
held_reason: null
lon: -121.3197661
lat: 44.056659780000004
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003311
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/80003311.py
model_file: models/oregon/deschutes/models-by-gers/4e457d6d-8929-46af-84bd-84854419e5ef.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.3197661
  lat: 44.056659780000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005e9ac70677545ec0ce5c96653e07464023884e2a75545ec0442564d64107464076f39e1477545ec0541454f943074640e6a5acf078545ec0df4b8688400746405e9ac70677545ec0ce5c96653e074640
  bbox:
  - -121.3198816
  - 44.0565917
  - -121.3196512
  - 44.0567619
  index_anchor_offset_m: 1.88
---

# 80003311 — McCann, Thomas, House

440 NW Congress St., Bend, Deschutes County, Oregon.

Status **finished**. GERS `4e457d6d-8929-46af-84bd-84854419e5ef`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003311.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003311 — McCann, Thomas, House (Bend)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/80003311-Text.pdf, 80003311-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2.5st Georgian Revival clapboard, cedar gable roof, 3 oversized pedimented dormers west front, 3-bay west facade, side columned porches with decks, shutters; photo white house dormers

Model: bespoke `pipeline/manual/80003311.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 175 m2, GERS `4e457d6d-8929-46af-84bd-84854419e5ef`).
Eave 7.0 m, total 10.0 m, roof `gable`, floors/opening rows 3,
front azimuth ~308deg. Features written in script: dormers:3, columns:4, chimneys:2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/80003311.py`; packet `models/oregon/by-gers/4e457d6d-8929-46af-84bd-84854419e5ef/model.gltf` +
`metadata.json` (134324 bytes, sha256 b06c5021f6bc…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003311-Text.pdf`), nomination photos viewed (`80003311-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: front columned portico was wrong: Sec7/photo show side columned porches with Chippendale-railed decks and three OVERSIZED pedimented dormers; front columns removed, large pedimented dormers and consoled entry gable added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
