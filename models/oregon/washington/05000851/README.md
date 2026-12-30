---
nrhp_ref: 05000851
nrhp_refs_all:
- 05000851
name: Taylor, Dr. W.R. and Eunice, House
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: 2212 "A" St.
gers_id: 45c0bf0e-7193-4a38-a443-02d1da559889
status: held
publishable: false
held_reason: Footprint 313m2 bbox26x14m merges house with carport/garage mass visible beside it; house
  alone is far smaller, needs rematch/split
lon: -123.1143154
lat: 45.522817
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000851.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000851.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000851
quality:
  verdict: held
  held_reason: Footprint 313m2 bbox26x14m merges house with carport/garage mass visible beside it; house
    alone is far smaller, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/05000851.py
model_file: models/oregon/washington/models-by-gers/45c0bf0e-7193-4a38-a443-02d1da559889.gltf
index: models/oregon/washington/index.yaml
---

# 05000851 — Taylor, Dr. W.R. and Eunice, House

2212 "A" St., Forest Grove, Washington County, Oregon.

Status **held** — held: Footprint 313m2 bbox26x14m merges house with carport/garage mass visible beside it; house alone is far smaller, needs rematch/split. GERS `45c0bf0e-7193-4a38-a443-02d1da559889`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000851.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 313m2 bbox26x14m merges house with carport/garage mass visible beside it; house alone is far smaller, needs rematch/split

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000851 — Taylor, Dr. W.R. and Eunice, House (Forest Grove)**

Verdict: Held for rematch
Held reason: Footprint 313m2 bbox26x14m merges house with carport/garage mass visible beside it; house alone is far smaller, needs rematch/split

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st Dutch Colonial Revival hollow-concrete Taylor house, stucco, near-full shed dormers front/back, full-width porch central rounded-arch roof pergola, south sunroom, north brick chimney; photo front

Model: bespoke `pipeline/manual/05000851.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 313 m2, GERS `45c0bf0e-7193-4a38-a443-02d1da559889`).
Eave 4.8 m, total 8.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arched porch/dormers added; merged held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/05000851.py`; packet `models/oregon/by-gers/45c0bf0e-7193-4a38-a443-02d1da559889/model.gltf` +
`metadata.json` (151103 bytes, sha256 536423b3a4b8…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/05000851-Text.pdf`), nomination photos viewed (`05000851-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; arched porch panel reduced, shed dormers enlarged, full-width porch. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 313m2 bbox26x14m merges house with carport/garage mass visible beside it; house alone is far smaller, needs rematch/split
