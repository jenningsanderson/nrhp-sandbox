---
nrhp_ref: '85001336'
nrhp_refs_all:
- '85001336'
name: Graves-Fisher-Strong House
state: oregon
county: Polk
county_slug: polk
city: Monmouth
address: 391 E. Jackson St.
gers_id: c3b62fc5-55b6-4dee-acc2-982da48236b3
status: finished
publishable: true
held_reason: null
lon: -123.2320813909091
lat: 44.849370609090904
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001336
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
source_script: pipeline/manual/85001336.py
model_file: models/oregon/polk/models-by-gers/c3b62fc5-55b6-4dee-acc2-982da48236b3.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.2320813909091
  lat: 44.849370609090904
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000001ef3a6c7dbce5ec026964a2eb56c4640a3dd32f1d8ce5ec0d9caf044b56c4640a3f43b03d9ce5ec0d18547d1b96c46404af1f109d9ce5ec0d18547d1b96c4640c76efa0ed9ce5ec017ea5509bb6c46400d5d3fb3dace5ec0caf0e9fbba6c46405b3fa2aedace5ec0838cdbc3b96c4640a87d29f2dace5ec0c54d57c1b96c464025e428e5dace5ec067237c94b66c464066d01acddbce5ec02c67ef8cb66c46401ef3a6c7dbce5ec026964a2eb56c4640
  bbox:
  - -123.2321656
  - 44.8492792
  - -123.2319911
  - 44.8494579
  index_anchor_offset_m: 2.26
---

# 85001336 — Graves-Fisher-Strong House

391 E. Jackson St., Monmouth, Polk County, Oregon.

Status **finished**. GERS `c3b62fc5-55b6-4dee-acc2-982da48236b3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001336.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85001336 — Graves-Fisher-Strong House (Monmouth)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Stick/Eastlake 2st+attic, variegated siding, cross gables sunbursts, porches bays, 3 chimneys semi-flared; aerial photo cross-gable roofs

Model: bespoke `pipeline/manual/85001336.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 197 m2, GERS `c3b62fc5-55b6-4dee-acc2-982da48236b3`).
Eave 6.0 m, total 9.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx-3,b.cy-2,10.2); chimney_at(b,b.cx+3,b.cy+2,10.2); bay(b,FRONT,t=0.8,w=2.4,depth=0.9,h0=0.3,h1=5.6)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/85001336.py`; packet `models/oregon/by-gers/c3b62fc5-55b6-4dee-acc2-982da48236b3/model.gltf` +
`metadata.json` (122608 bytes, sha256 be5535f76214…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: bay glass slab split per story; third chimney (Sec7 three chimneys), sunburst gable accent. Regenerated bespoke script; render3: render3. Verdict: Publishable.
