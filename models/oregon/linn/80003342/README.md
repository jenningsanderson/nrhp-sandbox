---
nrhp_ref: '80003342'
nrhp_refs_all:
- '80003342'
name: Parker, Moses, House
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 638 SE 5th St.
gers_id: 89ad370a-a2f9-4018-810a-c0b27d99a936
status: finished
publishable: true
held_reason: null
lon: -123.0971729
lat: 44.6356449
eave_height_m: 4.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003342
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
source_script: pipeline/manual/80003342.py
model_file: models/oregon/linn/models-by-gers/89ad370a-a2f9-4018-810a-c0b27d99a936.gltf
index: models/oregon/linn/index.yaml
---

# 80003342 — Parker, Moses, House

638 SE 5th St., Albany, Linn County, Oregon.

Status **finished**. GERS `89ad370a-a2f9-4018-810a-c0b27d99a936`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003342.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003342 — Parker, Moses, House, Albany**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/80003342-Text.pdf` + Photos `conflation/oregon/cache/80003342-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Gothic Revival 1875-77 1.5st T-plan 46x28ft drop siding steep cedar gables, 4/4 sash, north Bungalow gabled porch, lancet upper doors hood mouldings; photos steep cross gables north porch

Model: bespoke script `pipeline/manual/80003342.py`, rooted in Overture footprint 158 m2, GERS `89ad370a-a2f9-4018-810a-c0b27d99a936`, front outward azimuth 353 deg, eave 4.2 m, total 7.8 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/89ad370a-a2f9-4018-810a-c0b27d99a936/` (metadata.json + model.gltf only, 189171 bytes, sha256 f9924477ead4f6a1…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/80003342-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: two dormers not in photo; steep cross gable + lancet upper doors instead. Removed dormers, added cross-gable panel, lancet panels, gabled porch roof. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/89ad370a-a2f9-4018-810a-c0b27d99a936/` metadata.json + model.gltf only (193347 bytes, sha256 e47f4348af27…). No manifest/sculpt-progress updated, no publishing.
