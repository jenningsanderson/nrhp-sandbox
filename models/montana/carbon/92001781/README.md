---
nrhp_ref: '92001781'
nrhp_refs_all:
- '92001781'
name: Fromberg Methodist--Episcopal Church
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: Jct. of N. Montana Ave. and School St.
gers_id: 2d119131-b707-42f1-bb55-17910cbc7d52
status: finished
publishable: true
held_reason: null
lon: -108.90966777999995
lat: 45.39269010400005
eave_height_m: 4.4
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001781
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict publishable in judge_summary; sculpting package verdict UNJUDGED (no JUDGE.md, no rubric scores). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 23.9x16.5m L-shape consistent with church+rear ell addition
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to
    conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script
    pipeline/manual/92001781.py rooted in Overture footprint/GERS, no generic generator, no photo textures.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001781.py
model_file: models/montana/carbon/models-by-gers/2d119131-b707-42f1-bb55-17910cbc7d52.gltf
index: models/montana/carbon/index.yaml
---

# 92001781 — Fromberg Methodist--Episcopal Church

Jct. of N. Montana Ave. and School St., Fromberg, Carbon County, Montana.

Status **finished**. GERS `2d119131-b707-42f1-bb55-17910cbc7d52`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001781.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 23.9x16.5m L-shape consistent with church+rear ell addition

## Gaps

- Footprint west addition block larger than text ell proportions; composed church east/addition west within L envelope
- Exposed rafters/knee braces simplified to eave overhang

## Judge / review summary

Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/92001781.py rooted in Overture footprint/GERS, no generic generator, no photo textures. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001781 manual model review**

Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/92001781.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

White gable-front church east tower hex spire open belfry lancets + west ell addition. Render1 windows off-wall (mean-centroid coords); corrected to footprint bounds render2.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): publishable. Lancet/addition windows moved onto actual footprint walls (south/north/west/south-addition were inside or floating outside), south lancets reduced to uncovered pair per text, addition roof lowered, tower narrowed, hex spire slimmed/tallened, flared tiers reduced. Remaining: addition proportions vs text ell, rafter/knee-brace simplification. Iterations: 3.
