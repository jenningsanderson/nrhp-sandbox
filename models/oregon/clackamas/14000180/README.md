---
nrhp_ref: '14000180'
nrhp_refs_all:
- '14000180'
name: Oregon City Carnegie Library
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 606 John Adams St.
gers_id: 50ae14cc-ad15-4672-8623-f7401cf11628
status: held
publishable: false
held_reason: Latest Overture footprint 50ae14cc 1270m2 merges 58x68ft Carnegie library (367m2) with later
  expansion/adjacent mass; exact address/library place identity but historic lobe not delineated, footprint-fit
  2/5, held pending split/rematch.
lon: -122.6040391
lat: 45.355269
eave_height_m: 5.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000180
quality:
  verdict: held
  held_reason: Latest Overture footprint 50ae14cc 1270m2 merges 58x68ft Carnegie library (367m2) with
    later expansion/adjacent mass; exact address/library place identity but historic lobe not delineated,
    footprint-fit 2/5, held pending split/rematch.
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/14000180.py
model_file: models/oregon/clackamas/models-by-gers/50ae14cc-ad15-4672-8623-f7401cf11628.gltf
index: models/oregon/clackamas/index.yaml
---

# 14000180 — Oregon City Carnegie Library

606 John Adams St., Oregon City, Clackamas County, Oregon.

Status **held** — held: Latest Overture footprint 50ae14cc 1270m2 merges 58x68ft Carnegie library (367m2) with later expansion/adjacent mass; exact address/library place identity but historic lobe not delineated, footprint-fit 2/5, held pending split/rematch.. GERS `50ae14cc-ad15-4672-8623-f7401cf11628`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000180.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 1271m2 bbox50x47m vs original library about 58x68ft (367m2); merges later expansion/adjacent mass, needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14000180 — Oregon City Carnegie Library (Oregon City)**

Verdict: Held for rematch
Held reason: Footprint 1271m2 bbox50x47m vs original library about 58x68ft (367m2); merges later expansion/adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Exterior photo embedded in Text PDF (Photos PDF placeholder); viewed embedded photo.

Evidence: 1st+basement American Renaissance/Georgian Revival Carnegie library, red/yellow brick, paired pilasters, central pedimented portico, window bands, modillion entablature; embedded photo primary facade

Model: bespoke `pipeline/manual/14000180.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 1271 m2, GERS `50ae14cc-ad15-4672-8623-f7401cf11628`).
Eave 5.8 m, total 7.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
pedimented portico added; oversize held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/14000180.py`; packet `models/oregon/by-gers/50ae14cc-ad15-4672-8623-f7401cf11628/model.gltf` +
`metadata.json` (166994 bytes, sha256 bb71a455cbc8…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/14000180-Text.pdf`), nomination photos viewed (`14000180-Photos.pdf`, embedded exterior photos in the Text PDF), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; floating awning removed, portico reduced + pediment added, pilaster/entablature bands. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 1271m2 bbox50x47m vs original library about 58x68ft (367m2); merges later expansion/adjacent mass, needs rematch
