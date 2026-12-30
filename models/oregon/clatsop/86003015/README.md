---
nrhp_ref: '86003015'
nrhp_refs_all:
- '86003015'
name: Svenson Blacksmith Shop
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1769 Exchange St.
gers_id: 423faf1a-97d4-4c75-9342-53f0f76a84e0
status: finished
publishable: true
held_reason: null
lon: -123.82309794
lat: 46.188552879999996
eave_height_m: 6.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003015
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
source_script: pipeline/manual/86003015.py
model_file: models/oregon/clatsop/models-by-gers/423faf1a-97d4-4c75-9342-53f0f76a84e0.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82309794
  lat: 46.188552879999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000002b89ec83acf45ec004087a03271847407cc0f2d6aff45ec0872e4db6261847400cc39151aff45ec04b6947bb1b184740ba8b8bfeabf45ec0c84274081c1847402b89ec83acf45ec004087a0327184740
  bbox:
  - -123.8232324
  - 46.1883463
  - -123.8229977
  - 46.1886906
  index_anchor_offset_m: 4.02
---

# 86003015 — Svenson Blacksmith Shop

1769 Exchange St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `423faf1a-97d4-4c75-9342-53f0f76a84e0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003015.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86003015 — Svenson Blacksmith Shop (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/86003015-Text.pdf, 86003015-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st wood blacksmith shop, green fishscale asphalt shingles, tar roof, upper south/lower north levels; photo stepped false-front, full storefront glazing, side open shed

Model: bespoke `pipeline/manual/86003015.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 586 m2, GERS `423faf1a-97d4-4c75-9342-53f0f76a84e0`).
Eave 6.4 m, total 7.4 m, roof `flat`, floors/opening rows 2,
front azimuth ~176deg. Features written in script: falsefront.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: stepped false-front raised and trim-colored to read against roof. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/86003015.py`; packet `models/oregon/by-gers/423faf1a-97d4-4c75-9342-53f0f76a84e0/model.gltf` +
`metadata.json` (167309 bytes, sha256 a5297ae7d907…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/86003015-Text.pdf`), nomination photos viewed (`86003015-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: stepped false-front parapet (both ends, Sec7/photo) was missing and storefront read as side windows; wide stepped false front, full plate-glass storefront and east brick chimney added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
