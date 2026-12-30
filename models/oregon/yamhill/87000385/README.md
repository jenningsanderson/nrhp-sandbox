---
nrhp_ref: '87000385'
nrhp_refs_all:
- '87000385'
name: Mabee--Mayberry House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 309 Seventh St.
gers_id: fc4e6801-8ed0-47d2-9849-fc96dfdb8144
status: finished
publishable: true
held_reason: null
lon: -123.08239
lat: 45.218488
eave_height_m: 4.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000385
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
source_script: pipeline/manual/87000385.py
model_file: models/oregon/yamhill/models-by-gers/fc4e6801-8ed0-47d2-9849-fc96dfdb8144.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08239
  lat: 45.218488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000dcbddc2747c55ec0ff7a8505f79b4640ca6c904946c55ec0ee43de72f59b46400116f9f543c55ec069fd2d01f89b4640126745d444c55ec07a34d593f99b4640dcbddc2747c55ec0ff7a8505f79b4640
  bbox:
  - -123.082468
  - 45.218428
  - -123.082273
  - 45.218554
  index_anchor_offset_m: 1.56
---

# 87000385 — Mabee--Mayberry House

309 Seventh St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `fc4e6801-8ed0-47d2-9849-fc96dfdb8144`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000385.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000385 — Mabee--Mayberry House (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st I-plan shiplap, gable boxed eaves, 1/1 sash cornices shutters, recessed front porch square post side porch; photo gable+wing

Model: bespoke `pipeline/manual/87000385.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 96 m2, GERS `fc4e6801-8ed0-47d2-9849-fc96dfdb8144`).
Eave 4.0 m, total 7.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.5,w=2.6,h0=3.8,h=7.0); chimney_at(b,b.cx+2,b.cy,7.8)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/87000385.py`; packet `models/oregon/by-gers/fc4e6801-8ed0-47d2-9849-fc96dfdb8144/model.gltf` +
`metadata.json` (52125 bytes, sha256 acbbc1c38c2a…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: invented front gablet replaced by low shed dormer (I-plan photo), azimuth to recessed porch front. Regenerated bespoke script; render3: render3. Verdict: Publishable.
