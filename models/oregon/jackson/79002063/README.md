---
nrhp_ref: '79002063'
nrhp_refs_all:
- '79002063'
name: Atkinson, W. H., House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 125 N. Main St.
gers_id: b4cee3bc-f8ec-445d-aaaf-79179503d79c
status: finished
publishable: true
held_reason: null
lon: -122.71713638000001
lat: 42.19916042
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002063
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
source_script: pipeline/manual/79002063.py
model_file: models/oregon/jackson/models-by-gers/b4cee3bc-f8ec-445d-aaaf-79179503d79c.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71713638000001
  lat: 42.19916042
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000007472465e6ad5ec0919be1067c194540d9cef753e3ad5ec0541b9c887e194540d9107750e4ad5ec017c9682e811945403c293861e7ad5ec05449aeac7e19454007472465e6ad5ec0919be1067c194540
  bbox:
  - -122.7172473
  - 42.1990975
  - -122.717
  - 42.1992548
  index_anchor_offset_m: 2.02
---

# 79002063 — Atkinson, W. H., House

125 N. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `b4cee3bc-f8ec-445d-aaaf-79179503d79c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002063 — Atkinson, W. H., House (Ashland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/79002063-Text.pdf, 79002063-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st Italianate channel siding, pitched roof central gable, east front long veranda+balcony 4 posts, bay windows N/S, bracketed cornice, brick foundation; photo veranda balcony house

Model: bespoke `pipeline/manual/79002063.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 181 m2, GERS `b4cee3bc-f8ec-445d-aaaf-79179503d79c`).
Eave 6.8 m, total 9.4 m, roof `gable`, floors/opening rows 2,
front azimuth ~61deg. Features written in script: porch2, bay, cornice, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: central front gable added (render1 read as pyramid). Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/79002063.py`; packet `models/oregon/by-gers/b4cee3bc-f8ec-445d-aaaf-79179503d79c/model.gltf` +
`metadata.json` (111764 bytes, sha256 ce72a900c21d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/79002063-Text.pdf`), nomination photos viewed (`79002063-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: long veranda with arched openings and balcony (photo) read as slab+balconies; veranda posts, arch spandrels and bracketed cornice added per Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
