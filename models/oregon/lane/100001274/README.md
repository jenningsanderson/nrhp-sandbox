---
nrhp_ref: '100001274'
nrhp_refs_all:
- '100001274'
name: Triangle Lake Round Barn
state: oregon
county: Lane
county_slug: lane
city: Blachly
address: 19941 OR 36
gers_id: 91e57ffe-dbe6-4eb4-99f2-10a53cf88fba
status: finished
publishable: true
held_reason: null
lon: -123.5630641
lat: 44.1888426
eave_height_m: 4.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001274
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes round barn + attached milk house; noncontributing outbuildings
    not modelled separately
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/100001274.py
model_file: models/oregon/lane/models-by-gers/91e57ffe-dbe6-4eb4-99f2-10a53cf88fba.gltf
index: models/oregon/lane/index.yaml
---

# 100001274 — Triangle Lake Round Barn

19941 OR 36, Blachly, Lane County, Oregon.

Status **finished**. GERS `91e57ffe-dbe6-4eb4-99f2-10a53cf88fba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001274.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes round barn + attached milk house; noncontributing outbuildings not modelled separately

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100001274 — Triangle Lake Round Barn, Blachly**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/100001274-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: round dairy barn 1946-49 72ft diameter concrete-block walls painted red in photos, conical aluminum roof extended overhang, ten perimeter openings, attached rectangular milk house, cupola missing post-2015 (historic form shown small)

Model: bespoke script `pipeline/manual/100001274.py`, rooted in Overture footprint 531 m2, GERS `91e57ffe-dbe6-4eb4-99f2-10a53cf88fba`, front outward azimuth 180 deg, eave 4.4 m, total 10.2 m, 1 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint includes round barn + attached milk house; noncontributing outbuildings not modelled separately.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/91e57ffe-dbe6-4eb4-99f2-10a53cf88fba/` (metadata.json + model.gltf only, 89865 bytes, sha256 25b21c65c4436184…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/100001274-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: cupola shown as current though missing post-2015, cone overhang/openings weak; kept historic cupola labelled in REVIEW/metadata, added eave overhang ring + perimeter opening panels. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint includes round barn + attached milk house; noncontributing outbuildings not modelled separately.
Packet: `models/oregon/by-gers/91e57ffe-dbe6-4eb4-99f2-10a53cf88fba/` metadata.json + model.gltf only (107143 bytes, sha256 e52b2bd6167e…). No manifest/sculpt-progress updated, no publishing.
