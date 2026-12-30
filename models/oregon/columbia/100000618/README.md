---
nrhp_ref: '100000618'
nrhp_refs_all:
- '100000618'
name: United States Post Office (Scappoose)
state: oregon
county: Columbia
county_slug: columbia
city: Scappoose
address: 52643 Columbia R. Hwy.
gers_id: f9aa9cec-ebbe-4d78-a8d3-86813f254fe1
status: finished
publishable: true
held_reason: null
lon: -122.8786551
lat: 45.7593767
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000618
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint 578m2 vs 4516sqft building incl later loading dock/addition; dock mass
    retained in footprint walls
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/100000618.py
model_file: models/oregon/columbia/models-by-gers/f9aa9cec-ebbe-4d78-a8d3-86813f254fe1.gltf
index: models/oregon/columbia/index.yaml
---

# 100000618 — United States Post Office (Scappoose)

52643 Columbia R. Hwy., Scappoose, Columbia County, Oregon.

Status **finished**. GERS `f9aa9cec-ebbe-4d78-a8d3-86813f254fe1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100000618.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 578m2 vs 4516sqft building incl later loading dock/addition; dock mass retained in footprint walls

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100000618 — United States Post Office (Scappoose), Scappoose**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/100000618-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: Modern post office 1966 1st reinforced concrete flat roof east to US30, modular gray stucco full-height panels alternating plate glass/aluminum, forward east element six window panels entry north, west loading dock roll-ups; photos beige panel/glass box

Model: bespoke script `pipeline/manual/100000618.py`, rooted in Overture footprint 578 m2, GERS `f9aa9cec-ebbe-4d78-a8d3-86813f254fe1`, front outward azimuth 86 deg, eave 4.4 m, total 5.2 m, 1 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint 578m2 vs 4516sqft building incl later loading dock/addition; dock mass retained in footprint walls.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/f9aa9cec-ebbe-4d78-a8d3-86813f254fe1/` (metadata.json + model.gltf only, 106015 bytes, sha256 d16b46999034f7c3…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/100000618-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: full-height columns+entablature slab contradicted modular panel/glass post office; removed columns, added alternating panel mullions + forward entry element emphasis. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint 578m2 vs 4516sqft building incl later loading dock/addition; dock mass retained in footprint walls.
Packet: `models/oregon/by-gers/f9aa9cec-ebbe-4d78-a8d3-86813f254fe1/` metadata.json + model.gltf only (97638 bytes, sha256 0fb5ed9c8a1c…). No manifest/sculpt-progress updated, no publishing.
