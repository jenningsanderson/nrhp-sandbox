---
nrhp_ref: '100011838'
nrhp_refs_all:
- '100011838'
name: Mingus Park Community Building
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 850 W Park Roadway (previously 910 W Park Roadway)
gers_id: d5998155-6fe3-4b88-8679-697e8e430018
status: finished
publishable: true
held_reason: null
lon: -124.22755557272727
lat: 43.37336000909091
eave_height_m: 3.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011838.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011838.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011838
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: NPS pdfhost file absent; substitute Oregon SHPO nomination PDF (same nomination)
    cached as Text, photos embedded therein
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/100011838.py
model_file: models/oregon/coos/models-by-gers/d5998155-6fe3-4b88-8679-697e8e430018.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.22755557272727
  lat: 43.37336000909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000008d1315608e0e5fc0561234c1cbaf454081d5ecdc8f0e5fc03e5a9c31ccaf4540ce6f9868900e5fc0f631d582cdaf45404bd3fb21910e5fc0c1c2eee0ccaf4540e63b9dd0900e5fc021e5cc1bccaf4540d9bbf550910e5fc0162f1686c8af4540e59425df910e5fc046297c11c8af4540688de66d910e5fc0887a66eec6af454045d1a865900e5fc01d4eaac7c7af4540dbc4c9fd8e0e5fc04743215dc7af45408d1315608e0e5fc0561234c1cbaf4540
  bbox:
  - -124.2276533
  - 43.3732584
  - -124.2274399
  - 43.3734592
  index_anchor_offset_m: 2.13
---

# 100011838 — Mingus Park Community Building

850 W Park Roadway (previously 910 W Park Roadway), Coos Bay, Coos County, Oregon.

Status **finished**. GERS `d5998155-6fe3-4b88-8679-697e8e430018`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011838.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

NPS pdfhost file absent; substitute Oregon SHPO nomination PDF (same nomination) cached as Text, photos embedded therein

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100011838 — Mingus Park Community Building, Coos Bay**

Verdict: Publishable (pending separate reviewer)

Source: Substitute Oregon SHPO nomination PDF cached `conflation/oregon/cache/100011838-Text.pdf` (NPS pdfhost absent; photos embedded). Section 7 read; exterior photos viewed.

Evidence: Substitute SHPO nomination Sec7+embedded photos: WPA Rustic 1939-40 1st 1968sqft vertical D-log siding, tall Dutch gable cedar shakes, diagonal NW/SW gabled wings, west recessed porch log columns French doors, stone+brick chimneys, rock-veneer foundation, green plywood-covered windows in photos

Model: bespoke script `pipeline/manual/100011838.py`, rooted in Overture footprint 214 m2, GERS `d5998155-6fe3-4b88-8679-697e8e430018`, front outward azimuth 282 deg, eave 3.4 m, total 7.4 m, 1 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: NPS pdfhost file absent; substitute Oregon SHPO nomination PDF (same nomination) cached as Text, photos embedded therein.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/d5998155-6fe3-4b88-8679-697e8e430018/` (metadata.json + model.gltf only, 84040 bytes, sha256 afe2243f1054f4e8…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/100011838-Text.pdf`), substitute Oregon SHPO nomination PDF cached as Text with embedded photos (NPS pdfhost absent), exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: green pediment triangle misread trim colour as building form; photo/Sec7 Dutch-gable wood front, green only plywood window covers. Removed pediment, kept green panels, added log porch columns + brown gable panel. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: NPS pdfhost file absent; substitute Oregon SHPO nomination PDF (same nomination) cached as Text, photos embedded therein.
Packet: `models/oregon/by-gers/d5998155-6fe3-4b88-8679-697e8e430018/` metadata.json + model.gltf only (85653 bytes, sha256 3f149c6ab3f7…). No manifest/sculpt-progress updated, no publishing.
