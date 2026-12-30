---
nrhp_ref: '80003374'
nrhp_refs_all:
- '80003374'
name: Seven Hundred Five Davis Street Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2141 NW Davis St.
gers_id: 04d3e1fa-f601-4234-8faf-03ea37960281
status: finished
publishable: true
held_reason: null
lon: -122.69538042941178
lat: 45.52437489411765
eave_height_m: 21.0
total_height_m: 22.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003374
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
source_script: pipeline/manual/80003374.py
model_file: models/oregon/multnomah/models-by-gers/04d3e1fa-f601-4234-8faf-03ea37960281.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69538042941178
  lat: 45.52437489411765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000c58b2a687fac5ec02a1e17d522c34640f2fd1e0684ac5ec04d6ac3bc22c34640ece126fe83ac5ec0b4835b881fc346408dc2e4fc83ac5ec02ca0504f1fc34640b1e6b63382ac5ec091db8a581fc34640b27389d981ac5ec05062c6ca1ec34640c9b557d581ac5ec0036f92301dc3464016084cf182ac5ec0f131b32a1dc34640468ce8e882ac5ec02ecc9df419c34640e3d2e7597fac5ec0f94212071ac346400c52955b7fac5ec028ad09b31ac34640126e8d637fac5ec05cfc12961dc3464012e1babd7fac5ec0327d65941dc34640c5fe57c27fac5ec0e4abd3371fc34640cb90195e7fac5ec00e2b81391fc34640d1ac11667fac5ec03c759b2622c34640c58b2a687fac5ec02a1e17d522c34640
  bbox:
  - -122.6955581
  - 45.5242296
  - -122.6952729
  - 45.5245005
  index_anchor_offset_m: 2.33
---

# 80003374 — Seven Hundred Five Davis Street Apartments

2141 NW Davis St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `04d3e1fa-f601-4234-8faf-03ea37960281`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003374.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003374 — Seven Hundred Five Davis Street Apartments (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/80003374-Text.pdf, 80003374-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 7st apartments U-plan, red brick upper, off-white terra cotta base/cornice/frieze, balconies inner bays, flat parapet; photo brick tower terra cotta base balconies

Model: bespoke `pipeline/manual/80003374.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 519 m2, GERS `04d3e1fa-f601-4234-8faf-03ea37960281`).
Eave 21.0 m, total 22.2 m, roof `flat`, floors/opening rows 7,
front azimuth ~180deg. Features written in script: balconies, cornice, bands.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/80003374.py`; packet `models/oregon/by-gers/04d3e1fa-f601-4234-8faf-03ea37960281/model.gltf` +
`metadata.json` (1100777 bytes, sha256 9e00eb64f2e5…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003374-Text.pdf`), nomination photos viewed (`80003374-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: off-white terra cotta base/cornice/frieze and inner-bay balconies were missing; terra cotta base and crown bands with balcony rails added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
