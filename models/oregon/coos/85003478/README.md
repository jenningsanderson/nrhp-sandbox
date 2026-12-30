---
nrhp_ref: '85003478'
nrhp_refs_all:
- '85003478'
name: Myrtle Arms Apartment Building
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: Sixth and Central Sts.
gers_id: aa98abd9-ec7f-45f4-beff-7d6b795eadb1
status: finished
publishable: true
held_reason: null
lon: -124.21821580000001
lat: 43.36775342
eave_height_m: 10.8
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003478.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003478.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003478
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
source_script: pipeline/manual/85003478.py
model_file: models/oregon/coos/models-by-gers/aa98abd9-ec7f-45f4-beff-7d6b795eadb1.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21821580000001
  lat: 43.36775342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004d1b6904f60d5fc0ef02250516af4540879d7301f90d5fc0fb3a151516af45406f72ae17f90d5fc017597c540daf4540ff4f0f1bf60d5fc00b218c440daf45404d1b6904f60d5fc0ef02250516af4540
  bbox:
  - -124.2183284
  - 43.3675924
  - -124.2181407
  - 43.3678614
  index_anchor_offset_m: 3.3
---

# 85003478 — Myrtle Arms Apartment Building

Sixth and Central Sts., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `aa98abd9-ec7f-45f4-beff-7d6b795eadb1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003478.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003478 — Myrtle Arms Apartment Building (Coos Bay)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Mission Revival stucco apartments 50x100ft, shaped parapet vigas, roof garden penthouse hall, tile canopy entry fire escape; photo front parapet

Model: bespoke `pipeline/manual/85003478.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 438 m2, GERS `aa98abd9-ec7f-45f4-beff-7d6b795eadb1`).
Eave 10.8 m, total 12.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (band2(b,10.5,11.15,'accent',0.2); gablet(b,FRONT,t=0.5,w=4.0,h0=10.6,h=12.8)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/85003478.py`; packet `models/oregon/by-gers/aa98abd9-ec7f-45f4-beff-7d6b795eadb1/model.gltf` +
`metadata.json` (382232 bytes, sha256 b2dd82a49326…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: entrance arch + Mission gable moved from east long side to north entrance edge0 (50ft front, photo), belvedere glass slab walled, azimuth to north front. Regenerated bespoke script; render3: render3. Verdict: Publishable.
