---
nrhp_ref: '86002903'
nrhp_refs_all:
- '86002903'
name: Wesely, Joseph, House and Barn
state: oregon
county: Linn
county_slug: linn
city: Scio
address: 38712 OR 226
gers_id: 42befd6d-168d-4ba5-a39a-961872e02073
status: finished
publishable: true
held_reason: null
lon: -122.84903651428571
lat: 44.69730651428572
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002903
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
source_script: pipeline/manual/86002903.py
model_file: models/oregon/linn/models-by-gers/42befd6d-168d-4ba5-a39a-961872e02073.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.84903651428571
  lat: 44.69730651428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000741717fd57b65ec0cdf401374159464098384dfa56b65ec0b5b2333b415946407ada86f656b65ec0da0418963f594640223fd12b54b65ec0923eada23f594640f3ba343454b65ec0a82c5448435946402635b40158b65ec07275b63643594640741717fd57b65ec0cdf4013741594640
  bbox:
  - -122.8491215
  - 44.697253
  - -122.8488874
  - 44.6973658
  index_anchor_offset_m: 3.89
---

# 86002903 — Wesely, Joseph, House and Barn

38712 OR 226, Scio, Linn County, Oregon.

Status **finished**. GERS `42befd6d-168d-4ba5-a39a-961872e02073`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002903.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002903 — Wesely, Joseph, House and Barn (Scio)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Craftsman/Colonial 2.5st house 5600sqft, intersecting flared roofs porches columns bays dormers; barn separate contributing; photo elaborate gabled porch front

Model: bespoke `pipeline/manual/86002903.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 200 m2, GERS `42befd6d-168d-4ba5-a39a-961872e02073`).
Eave 6.8 m, total 11.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (bay(b,FRONT,t=0.25,w=2.8,depth=0.9,h0=0.3,h1=6.2); chimney_at(b,b.cx+4,b.cy-2,11.6)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/86002903.py`; packet `models/oregon/by-gers/42befd6d-168d-4ba5-a39a-961872e02073/model.gltf` +
`metadata.json` (118709 bytes, sha256 4532f2344325…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: bay glass slab split per story, azimuth to north front 3/4. Regenerated bespoke script; render3: render3. Verdict: Publishable.
