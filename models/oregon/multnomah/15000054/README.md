---
nrhp_ref: '15000054'
nrhp_refs_all:
- '15000054'
name: Lewis, C. Hunt and Gertrude McClintock, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 11645 SW. Military Ln.
gers_id: 44d56745-d595-4b8d-810d-5a5ab3a9eea2
status: finished
publishable: true
held_reason: null
lon: -122.6533628625
lat: 45.4407698875
eave_height_m: 7.6
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000054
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
source_script: pipeline/manual/15000054.py
model_file: models/oregon/multnomah/models-by-gers/44d56745-d595-4b8d-810d-5a5ab3a9eea2.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6533628625
  lat: 45.4407698875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000800000055aa9f92cea95ec083458f2969b8464014beadaacda95ec0a95038166fb846408f0134a5d0a95ec08b1de8fc6fb84640cb75093dd1a95ec0994ddb1a6cb84640cf6e884cd4a95ec01df0afd469b846409ae89898d3a95ec0fa1f05f467b8464006d671fcd0a95ec02928a0e469b8464055aa9f92cea95ec083458f2969b84640
  bbox:
  - -122.6535827
  - 45.4406724
  - -122.6531779
  - 45.4409176
  index_anchor_offset_m: 1.03
---

# 15000054 — Lewis, C. Hunt and Gertrude McClintock, House

11645 SW. Military Ln., Portland, Multnomah County, Oregon.

Status **finished**. GERS `44d56745-d595-4b8d-810d-5a5ab3a9eea2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000054.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**15000054 — Lewis, C. Hunt and Gertrude McClintock, House, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/15000054-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: 2.5st Jacobethan Tudor 1911, red-brick main volume parapet gables, angled secondary wing brick below half-timber above clipped gables, leaded casements, green awnings/oriel in photos, composition shingles, chimneys

Model: bespoke script `pipeline/manual/15000054.py`, rooted in Overture footprint 399 m2, GERS `44d56745-d595-4b8d-810d-5a5ab3a9eea2`, front outward azimuth 102 deg, eave 7.6 m, total 11.5 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/44d56745-d595-4b8d-810d-5a5ab3a9eea2/` (metadata.json + model.gltf only, 169189 bytes, sha256 9d2efbc97a9f5bc6…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/15000054-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: render2 wrapped pale half-timber band + central pediment + dormers over brick main volume; photo/Sec7 show red-brick parapet-gable front, half-timber only on angled wing, green awnings. Removed band/pediment/dormers, added twin brick parapet gables + terrace balustrade. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/44d56745-d595-4b8d-810d-5a5ab3a9eea2/` metadata.json + model.gltf only (163709 bytes, sha256 69bc2423c9c6…). No manifest/sculpt-progress updated, no publishing.
