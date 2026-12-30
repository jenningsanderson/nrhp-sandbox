---
nrhp_ref: '77001104'
nrhp_refs_all:
- '77001104'
name: Post and King Saloon
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: N. 2nd and E Sts.
gers_id: f71db2ea-6ec4-4b40-8116-903b4551f3db
status: finished
publishable: true
held_reason: null
lon: -120.34518305714286
lat: 42.190553571428566
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001104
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
source_script: pipeline/manual/77001104.py
model_file: models/oregon/lake/models-by-gers/f71db2ea-6ec4-4b40-8116-903b4551f3db.gltf
index: models/oregon/lake/index.yaml
anchor:
  lon: -120.34518305714286
  lat: 42.190553571428566
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000060d50fa015165ec062e3b0ea62184540a8b283a515165ec0a2da3bfe66184540c2e160ca1b165ec042a4f0ea661845407b04edc41b165ec0986c3cd86218454095ffda0b16165ec0cd23dae9621845407e78f1d915165ec0cd23dae96218454060d50fa015165ec062e3b0ea62184540
  bbox:
  - -120.3454462
  - 42.1905165
  - -120.3450699
  - 42.1906431
  index_anchor_offset_m: 6.82
---

# 77001104 — Post and King Saloon

N. 2nd and E Sts., Lakeview, Lake County, Oregon.

Status **finished**. GERS `f71db2ea-6ec4-4b40-8116-903b4551f3db`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001104.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001104 — Post and King Saloon (Lakeview)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Late Italianate 2st brick saloon, belt courses segmental 1/1 sash, arcaded front entrance flanked windows, brick parapet entablature; photo arcade front

Model: bespoke `pipeline/manual/77001104.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 428 m2, GERS `f71db2ea-6ec4-4b40-8116-903b4551f3db`).
Eave 7.6 m, total 8.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (band2(b,3.7,4.05,'trim',0.15); band2(b,6.7,7.0,'trim',0.15)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/77001104.py`; packet `models/oregon/by-gers/f71db2ea-6ec4-4b40-8116-903b4551f3db/model.gltf` +
`metadata.json` (251361 bytes, sha256 1c45c82002b6…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: arcaded front moved from north long side to east front edge0 (Sec7 symmetrically arcaded entrance flanked by windows), belt courses, azimuth to front. Regenerated bespoke script; render3: render3. Verdict: Publishable.
