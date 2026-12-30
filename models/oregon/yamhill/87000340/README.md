---
nrhp_ref: '87000340'
nrhp_refs_all:
- '87000340'
name: Nichols House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 303 Main St.
gers_id: a28cd932-aa40-474b-80da-2b95208637fc
status: held
publishable: false
held_reason: 'footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination'
lon: -123.0769776
lat: 45.221587
eave_height_m: 5.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000340
quality:
  verdict: held
  held_reason: 'footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination'
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-merged-or-wrong: 505m2/28x42m vs single rectangular
    church+tower in photo/nomination independentReview: castellated tower total corrected, azimuth to
    front; held confirmed (505m2 merged vs church+tower) (packet GERS previously modelled as 87000400
    Nichols House, tranche15; same merged footprint, held)'
sculpt: sculpt.py
source_script: pipeline/manual/87000340.py
model_file: models/oregon/yamhill/models-by-gers/a28cd932-aa40-474b-80da-2b95208637fc.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000340 — Nichols House

303 Main St., Dayton, Yamhill County, Oregon.

Status **held** — held: footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination. GERS `a28cd932-aa40-474b-80da-2b95208637fc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000340.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination

## Judge / review summary

Review verdicts: Verdict: Held — footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination independentReview: castellated tower total corrected, azimuth to front; held confirmed (505m2 merged vs church+tower) (packet GERS previously modelled as 87000400 Nichols House, tranche15; same merged footprint, held)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000340 — Dayton Methodist Episcopal Church (Dayton)**

Verdict: Held — footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Former Methodist church rectangular, Classic/Colonial Revival gable boxed eaves pedimented ends, 2-story square castellated bell tower north corner, rear 1-story addition; footprint 505m2/28x42m merged with neighbours

Model: bespoke `pipeline/manual/87000340.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 505 m2, GERS `a28cd932-aa40-474b-80da-2b95208637fc`).
Eave 5.2 m, total/ridge 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=3.4,h0=5.0,h=8.8). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/87000340.py`; packet `models/oregon/by-gers/a28cd932-aa40-474b-80da-2b95208637fc/model.gltf` +
`metadata.json` (189914 bytes, sha256 2f044cd7d593…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: castellated tower total corrected, azimuth to front; held confirmed (505m2 merged vs church+tower).

Render3: render3. Verdict: held. Held reason: footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination.
