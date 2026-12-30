---
nrhp_ref: '87001507'
nrhp_refs_all:
- '87001507'
name: Pittock Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 921 S.W. Washington St.
gers_id: f2e504a3-211f-45a6-94b2-7628a2190179
status: held
publishable: false
held_reason: HELD footprint solid polygon includes U-plan courtyard void
lon: -122.680704
lat: 45.5215436
eave_height_m: 30.0
total_height_m: 31.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001507
quality:
  verdict: held
  held_reason: HELD footprint solid polygon includes U-plan courtyard void
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD footprint solid polygon includes U-plan courtyard void
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint solid polygon includes U-plan courtyard
    void'
sculpt: sculpt.py
source_script: pipeline/manual/87001507.py
model_file: models/oregon/multnomah/models-by-gers/f2e504a3-211f-45a6-94b2-7628a2190179.gltf
index: models/oregon/multnomah/index.yaml
---

# 87001507 — Pittock Block

921 S.W. Washington St., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint solid polygon includes U-plan courtyard void. GERS `f2e504a3-211f-45a6-94b2-7628a2190179`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001507.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint solid polygon includes U-plan courtyard void

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint solid polygon includes U-plan courtyard void

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001507 — Pittock Block, Portland**

Verdict: held — HELD footprint solid polygon includes U-plan courtyard void
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 8st U-plan buff brick terra cotta, 2st base 5st shaft 1st capital, Washington court 90x50ft 3rd-8th, symmetrical entrance storefronts, triglyph cornice; photo S. HELD footprint solid incl courtyard void
Model: eave 30.0m total 31.2m, rooted in Overture footprint/GERS f2e504a3-211f-45a6-94b2-7628a2190179 (3858m2), bespoke script pipeline/manual/87001507.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/87001507.py; models/oregon/by-gers/f2e504a3-211f-45a6-94b2-7628a2190179/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/87001507.py`: held confirmed: ear-clipped cap respects U-court void (no fan over courtyard) + base/shaft/capital bands.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **held** — HELD footprint solid polygon includes U-plan courtyard void.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
