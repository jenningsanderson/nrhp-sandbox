---
nrhp_ref: '02001547'
nrhp_refs_all:
- '02001547'
name: Moncure Tipi
state: montana
county: Big Horn
county_slug: big_horn
city: Busby
address: MT 212
gers_id: 88b7274d-8bdb-4a5c-b480-cef6e24bf188
status: held
publishable: false
held_reason: Footprint 8.6x16.7m rectangle vs circular conical tipi (likely merged with west dugout garage);
  nomination diameter/pole dimensions contradictory; sculpted but held pending rematch.
lon: null
lat: null
eave_height_m: 0
total_height_m: 12.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001547.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001547.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001547
quality:
  verdict: legacy-review-held
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict HELD in judge_summary; sculpting package verdict UNJUDGED (no JUDGE.md, no rubric scores). Status/held_reason fields are separate.'
  held_reason: Footprint 8.6x16.7m rectangle vs circular conical tipi (likely merged with west dugout
    garage); nomination diameter/pole dimensions contradictory; sculpted but held pending rematch.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: HELD. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/,
    pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/02001547.py
    rooted in Overture footprint/GERS, no generic generator, no photo textures.'
sculpt: sculpt.py
source_script: pipeline/manual/02001547.py
model_file: models/montana/big_horn/models-by-gers/88b7274d-8bdb-4a5c-b480-cef6e24bf188.gltf
index: models/montana/big_horn/index.yaml
---

# 02001547 — Moncure Tipi

MT 212, Busby, Big Horn County, Montana.

Status **held** — held: Footprint 8.6x16.7m rectangle vs circular conical tipi (likely merged with west dugout garage); nomination diameter/pole dimensions contradictory; sculpted but held pending rematch.. GERS `88b7274d-8bdb-4a5c-b480-cef6e24bf188`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001547.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: HELD. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/02001547.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001547 manual model review**

Verdict: HELD. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/02001547.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

Conical cedar-shingle tipi, dormers, NW+upper doors, peak stack vs photos. Render1 shingle bands had capped discs; fixed uncapped bands render2. Footprint 8.6x16.7m rectangle vs circular cone, text dims contradictory (20ft dia vs 70ft poles), likely merged w/ west garage. Held pending rematch.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): HELD (unchanged). Cone lowered 13->11.8m to photo height/base ratio, finer/thinner shingle bands, dormers shrunk/lowered/flush, upper door + NW door shrunk, peak poles/stack reduced. Remaining gaps: rectangular merged footprint vs circular cone, contradictory text dims, garage not modeled. Iterations: 3.
