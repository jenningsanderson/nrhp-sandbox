---
nrhp_ref: '78002323'
nrhp_refs_all:
- '78002323'
name: Trenkmann Houses
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 525 NW 17th Ave., 526 NW 18th Ave., 1704, 1710, 1716, 1720, 1728, 1734 NW Hoyt St.
gers_id: 4017db3c-ea9f-42cb-8a4b-72c7b4df6ebb
status: held
publishable: false
held_reason: Eight-house Hoyt Street ensemble; footprint merges several houses/fragment, needs multi-packet/rematch
lon: -122.6886981
lat: 45.5276103
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002323
quality:
  verdict: held
  held_reason: Eight-house Hoyt Street ensemble; footprint merges several houses/fragment, needs multi-packet/rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-ensemble-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Eight-house Hoyt Street ensemble; footprint merges
    several houses/fragment, needs multi-packet/rematch | Verdict: held — held confirmed for rematch:
    Eight-house Hoyt Street ensemble; footprint merges several houses/fragment, needs multi-packet/rematch'
sculpt: sculpt.py
source_script: pipeline/manual/78002323.py
model_file: models/oregon/multnomah/models-by-gers/4017db3c-ea9f-42cb-8a4b-72c7b4df6ebb.gltf
index: models/oregon/multnomah/index.yaml
---

# 78002323 — Trenkmann Houses

525 NW 17th Ave., 526 NW 18th Ave., 1704, 1710, 1716, 1720, 1728, 1734 NW Hoyt St., Portland, Multnomah County, Oregon.

Status **held** — held: Eight-house Hoyt Street ensemble; footprint merges several houses/fragment, needs multi-packet/rematch. GERS `4017db3c-ea9f-42cb-8a4b-72c7b4df6ebb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002323.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-ensemble-merged

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Eight-house Hoyt Street ensemble; footprint merges several houses/fragment, needs multi-packet/rematch | Verdict: held — held confirmed for rematch: Eight-house Hoyt Street ensemble; footprint merges several houses/fragment, needs multi-packet/rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002323 — Trenkmann Houses, Portland**

Verdict: HELD — Eight-house Hoyt Street ensemble; footprint merges several houses/fragment, needs multi-packet/rematch

Source: NPS nomination Text `conflation/oregon/cache/78002323-Text.pdf` + Photos `conflation/oregon/cache/78002323-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: eight balloon-frame houses brick foundations, tongue-groove lower patterned cedar shingle upper, slanted bays, arched-bracket porches turned pillars, ornate brick chimneys; photos row + individual Queen Anne fronts

Model: bespoke script `pipeline/manual/78002323.py`, rooted in Overture footprint 664 m2, GERS `4017db3c-ea9f-42cb-8a4b-72c7b4df6ebb`, front outward azimuth 359 deg, eave 6.8 m, total 10.2 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-ensemble-merged.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/4017db3c-ea9f-42cb-8a4b-72c7b4df6ebb/` (metadata.json + model.gltf only, 201370 bytes, sha256 bcccae4e6fabe76b…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Eight-house Hoyt Street ensemble; footprint merges several houses/fragment, needs multi-packet/rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/78002323-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: duplicated bay/porch suggested ensemble on fragment footprint; kept single-house reading, added arched-bracket porch panel + ornate chimney cap. Held eight-house ensemble confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-ensemble-merged.
Packet: `models/oregon/by-gers/4017db3c-ea9f-42cb-8a4b-72c7b4df6ebb/` metadata.json + model.gltf only (196192 bytes, sha256 41d5778523d6…). No manifest/sculpt-progress updated, no publishing.
