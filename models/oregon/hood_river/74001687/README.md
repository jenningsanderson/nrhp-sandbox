---
nrhp_ref: '74001687'
nrhp_refs_all:
- '74001687'
name: Cloud Cap Inn
state: oregon
county: Hood River
county_slug: hood_river
city: Mt. Hood
address: NE flank of Mt. Hood in Mt. Hood National Forest
gers_id: c5e14e83-6b0c-47d4-af4a-e773b107460f
status: finished
publishable: true
held_reason: null
lon: -121.65449186363635
lat: 45.40405
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001687.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001687.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001687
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
source_script: pipeline/manual/74001687.py
model_file: models/oregon/hood_river/models-by-gers/c5e14e83-6b0c-47d4-af4a-e773b107460f.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.65449186363635
  lat: 45.40405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000f00a8edce4695ec0e8db82a5bab346406c51b010e7695ec04ea72b8eb9b34640604a6e5ee6695ec0084955c9b6b346403847c263e4695ec072cbfdc4b7b3464045717d0ee2695ec0cc029255b6b346405d9fde31e1695ec05d9bd722b3b34640238d6555df695ec05cdd561fb4b346400a8d1656e0695ec0d20149d8b7b34640bd4e8f12e0695ec066d58cb1b8b34640388cdd99e4695ec094f1947abbb34640f00a8edce4695ec0e8db82a5bab34640
  bbox:
  - -121.6547281
  - 45.4039043
  - -121.6542562
  - 45.4041589
  index_anchor_offset_m: 6.59
---

# 74001687 — Cloud Cap Inn

NE flank of Mt. Hood in Mt. Hood National Forest, Mt. Hood, Hood River County, Oregon.

Status **finished**. GERS `c5e14e83-6b0c-47d4-af4a-e773b107460f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001687.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001687 — Cloud Cap Inn (Mt. Hood)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/74001687-Text.pdf, 74001687-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1st Shingle-style C-plan 3 sections 30deg, moderate hip shingle roof, lap log walls, dry-stone foundation, 2 chimneys, small-paned windows; photo low log inn hip roofs chimneys

Model: bespoke `pipeline/manual/74001687.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 441 m2, GERS `c5e14e83-6b0c-47d4-af4a-e773b107460f`).
Eave 3.6 m, total 6.2 m, roof `hip`, floors/opening rows 1,
front azimuth ~24deg. Features written in script: stonebase, chimneys:2, logbands.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/74001687.py`; packet `models/oregon/by-gers/c5e14e83-6b0c-47d4-af4a-e773b107460f/model.gltf` +
`metadata.json` (109608 bytes, sha256 1126854e40e6…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/74001687-Text.pdf`), nomination photos viewed (`74001687-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: C-plan three sections and massive stone foundation/chimneys read as one long low bar; story-high dry-stone foundation band and large stone+brick chimneys added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
