---
nrhp_ref: '99000785'
nrhp_refs_all:
- '99000785'
name: Milde, Gottlieb and Della, Barn
state: oregon
county: Linn
county_slug: linn
city: Brownsville
address: 36898 Northern Dr.
gers_id: fab6b95a-7b46-404d-932b-84441d478986
status: held
publishable: false
held_reason: Footprint 232m2 vs 32x40ft barn (119m2); merges loafing shed/additions, needs rematch
lon: -122.9165326
lat: 44.3759292
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000785.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000785.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000785
quality:
  verdict: held
  held_reason: Footprint 232m2 vs 32x40ft barn (119m2); merges loafing shed/additions, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 232m2 vs 32x40ft barn (119m2); merges loafing
    shed/additions, needs rematch | Verdict: held — held confirmed for rematch: Footprint 232m2 vs 32x40ft
    barn (119m2); merges loafing shed/additions, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/99000785.py
model_file: models/oregon/linn/models-by-gers/fab6b95a-7b46-404d-932b-84441d478986.gltf
index: models/oregon/linn/index.yaml
---

# 99000785 — Milde, Gottlieb and Della, Barn

36898 Northern Dr., Brownsville, Linn County, Oregon.

Status **held** — held: Footprint 232m2 vs 32x40ft barn (119m2); merges loafing shed/additions, needs rematch. GERS `fab6b95a-7b46-404d-932b-84441d478986`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000785.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 232m2 vs 32x40ft barn (119m2); merges loafing shed/additions, needs rematch | Verdict: held — held confirmed for rematch: Footprint 232m2 vs 32x40ft barn (119m2); merges loafing shed/additions, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000785 — Milde, Gottlieb and Della, Barn, Brownsville**

Verdict: HELD — Footprint 232m2 vs 32x40ft barn (119m2); merges loafing shed/additions, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/99000785-Text.pdf` + Photos `conflation/oregon/cache/99000785-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 32x40ft gambrel barn 1929 red board-and-batten white trim, wood-shake gambrel, cupola louvered cross-gable + two ventilators, hay hood/doors north, shed east, 6-light windows; photos red gambrel cupola

Model: bespoke script `pipeline/manual/99000785.py`, rooted in Overture footprint 232 m2, GERS `fab6b95a-7b46-404d-932b-84441d478986`, front outward azimuth 359 deg, eave 4.6 m, total 8.2 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-oversize-merged.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/fab6b95a-7b46-404d-932b-84441d478986/` (metadata.json + model.gltf only, 110533 bytes, sha256 470c56e47fc53960…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 232m2 vs 32x40ft barn (119m2); merges loafing shed/additions, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/99000785-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: hip roof + duplicated cupola boxes/cones vs photo gambrel barn with single cupola; removed duplicate cupola, added gambrel shoulder planes + lean-to shed roof. Held merged footprint confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-oversize-merged.
Packet: `models/oregon/by-gers/fab6b95a-7b46-404d-932b-84441d478986/` metadata.json + model.gltf only (113997 bytes, sha256 50dcfc52a1cc…). No manifest/sculpt-progress updated, no publishing.
