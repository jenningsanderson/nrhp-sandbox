---
nrhp_ref: '100006186'
nrhp_refs_all:
- '100006186'
name: J. K. Gill Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 408 SW 5th Ave.
gers_id: 10f18fcf-3e25-4edc-b982-47d3a63ba7cf
status: finished
publishable: true
held_reason: null
lon: -122.67633344444445
lat: 45.52048498888889
eave_height_m: 36.4
total_height_m: 37.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006186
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
source_script: pipeline/manual/100006186.py
model_file: models/oregon/multnomah/models-by-gers/10f18fcf-3e25-4edc-b982-47d3a63ba7cf.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67633344444445
  lat: 45.52048498888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000004141cea046ab5ec0ed212b099ac246405487815344ab5ec0b360e28fa2c2464036994c7045ab5ec05915e126a3c24640f2214d614aab5ec0e10621c5a5c24640b6d5517a4bab5ec0f50df1b4a1c24640e59b6d6e4cab5ec03851a62c9ec24640dfdb99ae4cab5ec0b087403f9dc24640925b936e4bab5ec03f5ccd959cc246404141cea046ab5ec0ed212b099ac24640
  bbox:
  - -122.6765553
  - 45.5203258
  - -122.6760453
  - 45.5206839
  index_anchor_offset_m: 3.51
---

# 100006186 — J. K. Gill Company Building

408 SW 5th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `10f18fcf-3e25-4edc-b982-47d3a63ba7cf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006186.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100006186 — J. K. Gill Company Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: SUBSTITUTE labelled: NPS Text/Photos not digitized (not-pdf response); Oregon SHPO nomination copy read via search result, no nomination photo viewed.

Evidence: SUBSTITUTE (NPS Text/Photos not digitized): Oregon SHPO nomination copy via search: 10st Commercial Style concrete stucco, pilaster bays, 3-level storefront base, paired windows above, parapet medallion frieze, 100x100ft corner lot; no nomination photo viewed

Model: bespoke `pipeline/manual/100006186.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 953 m2, GERS `10f18fcf-3e25-4edc-b982-47d3a63ba7cf`).
Eave 36.4 m, total 37.2 m, roof `flat`, floors/opening rows 10,
front azimuth ~291deg. Features written in script: cornice, bands.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/100006186.py`; packet `models/oregon/by-gers/10f18fcf-3e25-4edc-b982-47d3a63ba7cf/model.gltf` +
`metadata.json` (862595 bytes, sha256 c2adef06b2ca…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: substitute SHPO description (NPS Text/Photos not digitized, no nomination photo viewed; not reverified).
Largest discrepancy fix: substitute-source building (NPS nomination not digitized, no nomination photo viewed; not reverified): pilaster bays, three-level storefront base and medallion frieze added per SHPO substitute description. Regenerated bespoke script (no procedural generator), render3 saved: render3.
