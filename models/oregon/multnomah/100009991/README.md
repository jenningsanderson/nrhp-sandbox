---
nrhp_ref: '100009991'
nrhp_refs_all:
- '100009991'
name: Rex Arms Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1230 SE Morrison Street
gers_id: 7c219b8d-bc5b-4499-8220-fbdfcc3d142a
status: finished
publishable: true
held_reason: null
lon: -122.65292588888889
lat: 45.51702496666667
eave_height_m: 15.0
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009991.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009991.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009991
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100009991.py
model_file: models/oregon/multnomah/models-by-gers/7c219b8d-bc5b-4499-8220-fbdfcc3d142a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65292588888889
  lat: 45.51702496666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000075ef9705c9a95ec0d1e1c6d22cc24640abd1ab01caa95ec0d1e1c6d22cc24640abd1ab01caa95ec0e1deeb5a31c246404a4ad5d1cca95ec0e1deeb5a31c246404a4ad5d1cca95ec0a4cbf67c28c24640d600a5a1c6a95ec0a4cbf67c28c24640d600a5a1c6a95ec0e1deeb5a31c2464076c185e1c8a95ec0e1deeb5a31c2464075ef9705c9a95ec0d1e1c6d22cc24640
  bbox:
  - -122.6531262
  - 45.5168606
  - -122.6527485
  - 45.5171312
  index_anchor_offset_m: 9.82
---

# 100009991 — Rex Arms Apartments

1230 SE Morrison Street, Portland, Multnomah County, Oregon.

Status **finished**. GERS `7c219b8d-bc5b-4499-8220-fbdfcc3d142a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009991.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100009991 — Rex Arms Apartments, Portland**

Verdict: publishable
Source: Substitute nomination via Oregon SHPO Heritage Data / web copy, labelled in metadata (NPS PDF returned placeholder, not digitized); text read + photos viewed in substitute
Evidence: SUBSTITUTE OR-SHPO: 4st+daylight basement Renaissance Revival U-plan deep red brick rusticated basement/1st, stucco belt courses, pilasters, flat-arch hoods, metal balconies, sheet-metal cornice; photos in nomination
Model: eave 15.0m total 16.2m, rooted in Overture footprint/GERS 7c219b8d-bc5b-4499-8220-fbdfcc3d142a (810m2), bespoke script pipeline/manual/100009991.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/100009991.py; models/oregon/by-gers/7c219b8d-bc5b-4499-8220-fbdfcc3d142a/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: substitute OR-SHPO nomination PDF in cache (Section 7 + photos) + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/100009991.py`: parapet deck cap respecting U-court + rusticated base/belt courses + balconies.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
