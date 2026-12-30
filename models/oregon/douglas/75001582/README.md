---
nrhp_ref: '75001582'
nrhp_refs_all:
- '75001582'
name: Willis, Judge William R., House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 744 SE Rose St.
gers_id: a2992bba-9016-490c-b2a4-e378a850c8c1
status: held
publishable: false
held_reason: Footprint 1503m2 bbox50x58m vs house volumes totalling roughly 150m2; merges surrounding
  downtown mass, needs rematch
lon: -123.3466977
lat: 43.208086
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001582
quality:
  verdict: held
  held_reason: Footprint 1503m2 bbox50x58m vs house volumes totalling roughly 150m2; merges surrounding
    downtown mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/75001582.py
model_file: models/oregon/douglas/models-by-gers/a2992bba-9016-490c-b2a4-e378a850c8c1.gltf
index: models/oregon/douglas/index.yaml
---

# 75001582 — Willis, Judge William R., House

744 SE Rose St., Roseburg, Douglas County, Oregon.

Status **held** — held: Footprint 1503m2 bbox50x58m vs house volumes totalling roughly 150m2; merges surrounding downtown mass, needs rematch. GERS `a2992bba-9016-490c-b2a4-e378a850c8c1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001582.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 1503m2 bbox50x58m vs house volumes totalling roughly 150m2; merges surrounding downtown mass, needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**75001582 — Willis, Judge William R., House (Roseburg)**

Verdict: Held for rematch
Held reason: Footprint 1503m2 bbox50x58m vs house volumes totalling roughly 150m2; merges surrounding downtown mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Bracketed Villa Willis house, main 29x39ft + library/kitchen ells, 2st bay windows, flat porch ornamental railing, low-medium gables pediment over bay; historic NE photo

Model: bespoke `pipeline/manual/75001582.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 1503 m2, GERS `a2992bba-9016-490c-b2a4-e378a850c8c1`).
Eave 7.2 m, total 10.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
bay/porch/gablet added; huge-footprint held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/75001582.py`; packet `models/oregon/by-gers/a2992bba-9016-490c-b2a4-e378a850c8c1/model.gltf` +
`metadata.json` (215117 bytes, sha256 2f5e1a522b71…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/75001582-Text.pdf`), nomination photos viewed (`75001582-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; porch narrowed, 2-story bay raised, pediment gable reduced. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 1503m2 bbox50x58m vs house volumes totalling roughly 150m2; merges surrounding downtown mass, needs rematch
