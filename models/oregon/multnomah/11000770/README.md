---
nrhp_ref: '11000770'
nrhp_refs_all:
- '11000770'
name: Portland Public Service Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1120 SW. 5th Ave.
gers_id: ce5fb55c-e036-410e-82f2-326a9368a3f9
status: finished
publishable: true
held_reason: null
lon: -122.6800468
lat: 45.517505
eave_height_m: 58.0
total_height_m: 61.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000770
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
source_script: pipeline/manual/11000770.py
model_file: models/oregon/multnomah/models-by-gers/ce5fb55c-e036-410e-82f2-326a9368a3f9.gltf
index: models/oregon/multnomah/index.yaml
---

# 11000770 — Portland Public Service Building

1120 SW. 5th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `ce5fb55c-e036-410e-82f2-326a9368a3f9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000770.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000770 — Portland Public Service Building, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/11000770-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: Postmodern Portland Building 1982 15st full 200x200ft block c200ft roof, green tile base off-white stucco mirrored glass terracotta tile sky-blue penthouse, garlands N/S giant pilasters/keystones E/W, Portlandia copper statue west entry pedestal; Overture 22fl/66m rejected

Model: bespoke script `pipeline/manual/11000770.py`, rooted in Overture footprint 3753 m2, GERS `ce5fb55c-e036-410e-82f2-326a9368a3f9`, front outward azimuth 291 deg, eave 58.0 m, total 61.0 m, 15 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/ce5fb55c-e036-410e-82f2-326a9368a3f9/` (metadata.json + model.gltf only, 2029930 bytes, sha256 3fa7a3b08bff39a5…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/11000770-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: whole flat roof sky-blue; Sec7 sky-blue only penthouse, main roof neutral. Recoloured roof neutral, penthouse sky-blue, removed floating crests, garland/keystone band emphasis. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/ce5fb55c-e036-410e-82f2-326a9368a3f9/` metadata.json + model.gltf only (2029892 bytes, sha256 6e6aab1fba0e…). No manifest/sculpt-progress updated, no publishing.
