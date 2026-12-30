---
nrhp_ref: '94000807'
nrhp_refs_all:
- '94000807'
name: Root--Banks House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 11 N. Peach St. (1000 W. Main St.)
gers_id: a1e6f676-1544-45a3-aed0-4fddb7e83154
status: held
publishable: false
held_reason: Footprint 458m2 for single-story house with separate garage/apartment; merges house+garage/addition
  mass, needs rematch
lon: -122.8827369
lat: 42.323986
eave_height_m: 3.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000807.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000807.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000807
quality:
  verdict: held
  held_reason: Footprint 458m2 for single-story house with separate garage/apartment; merges house+garage/addition
    mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged-garage
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 458m2 for single-story house with separate
    garage/apartment; merges house+garage/addition mass, needs rematch | Verdict: held — held confirmed
    for rematch: Footprint 458m2 for single-story house with separate garage/apartment; merges house+garage/addition
    mass, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/94000807.py
model_file: models/oregon/jackson/models-by-gers/a1e6f676-1544-45a3-aed0-4fddb7e83154.gltf
index: models/oregon/jackson/index.yaml
---

# 94000807 — Root--Banks House

11 N. Peach St. (1000 W. Main St.), Medford, Jackson County, Oregon.

Status **held** — held: Footprint 458m2 for single-story house with separate garage/apartment; merges house+garage/addition mass, needs rematch. GERS `a1e6f676-1544-45a3-aed0-4fddb7e83154`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000807.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-garage

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 458m2 for single-story house with separate garage/apartment; merges house+garage/addition mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint 458m2 for single-story house with separate garage/apartment; merges house+garage/addition mass, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94000807 — Root--Banks House, Medford**

Verdict: HELD — Footprint 458m2 for single-story house with separate garage/apartment; merges house+garage/addition mass, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/94000807-Text.pdf` + Photos `conflation/oregon/cache/94000807-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 1st Arts&Crafts/Tudor 1915+1922 weatherboard+brick wood shake, half-timber gables swept thatch-like eaves raking cornices pendants, brick porch piers; photos low sprawling steep gables

Model: bespoke script `pipeline/manual/94000807.py`, rooted in Overture footprint 458 m2, GERS `a1e6f676-1544-45a3-aed0-4fddb7e83154`, front outward azimuth 0 deg, eave 3.8 m, total 7.4 m, 1 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-merged-garage.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/a1e6f676-1544-45a3-aed0-4fddb7e83154/` (metadata.json + model.gltf only, 92171 bytes, sha256 23f40dec2d91c874…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 458m2 for single-story house with separate garage/apartment; merges house+garage/addition mass, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/94000807-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: half-timber gables + swept eaves not legible; added half-timber gable panel/studs + swept eave band. Held house+garage merged footprint confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-merged-garage.
Packet: `models/oregon/by-gers/a1e6f676-1544-45a3-aed0-4fddb7e83154/` metadata.json + model.gltf only (98658 bytes, sha256 e12647f36313…). No manifest/sculpt-progress updated, no publishing.
