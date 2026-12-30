---
nrhp_ref: '87000405'
nrhp_refs_all:
- '87000405'
name: Rippey House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 533 Ash St.
gers_id: 086608f3-4735-48e0-9091-7a414ce70dd3
status: finished
publishable: true
held_reason: null
lon: -123.08185920000001
lat: 45.2222924
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000405
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000405.py
model_file: models/oregon/yamhill/models-by-gers/086608f3-4735-48e0-9091-7a414ce70dd3.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08185920000001
  lat: 45.2222924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000fe0e45813ec55ec06b0c3a21749c46407b4ace893dc55ec0e3a430ef719c4640ca3505323bc55ec02a1dacff739c46404cfa7b293cc55ec0b284b531769c4640fe0e45813ec55ec06b0c3a21749c4640
  bbox:
  - -123.08194
  - 45.222227
  - -123.081738
  - 45.222357
  index_anchor_offset_m: 1.58
---

# 87000405 — Rippey House

533 Ash St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `086608f3-4735-48e0-9091-7a414ce70dd3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000405.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000405 — Rippey House (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne T-plan 2st 3-bay, beveled/shiplap siding gable boxed eaves, 2 interior brick chimneys, 2st front bay bellcast roof, enclosed porches; photo bay front

Model: bespoke `pipeline/manual/87000405.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 116 m2, GERS `086608f3-4735-48e0-9091-7a414ce70dd3`).
Eave 6.0 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx-3,b.cy,9.6); chimney_at(b,b.cx+3,b.cy,9.6); gablet(b,FRONT,t=0.62,w=3.2,h0=6.0,h=8.8)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/87000405.py`; packet `models/oregon/by-gers/086608f3-4735-48e0-9091-7a414ce70dd3/model.gltf` +
`metadata.json` (98809 bytes, sha256 a5104ec70566…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: bay glass slab split per story, azimuth to front. Regenerated bespoke script; render3: render3. Verdict: Publishable.
