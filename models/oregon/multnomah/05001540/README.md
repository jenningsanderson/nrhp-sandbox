---
nrhp_ref: '05001540'
nrhp_refs_all:
- '05001540'
name: Miller, Fred O., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2339 NE Thompson St.
gers_id: 79e13f61-5898-4db3-a399-30116867894b
status: finished
publishable: true
held_reason: null
lon: -122.6415266
lat: 45.5391912
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001540.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001540.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001540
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
source_script: pipeline/manual/05001540.py
model_file: models/oregon/multnomah/models-by-gers/79e13f61-5898-4db3-a399-30116867894b.gltf
index: models/oregon/multnomah/index.yaml
---

# 05001540 — Miller, Fred O., House

2339 NE Thompson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `79e13f61-5898-4db3-a399-30116867894b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001540.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001540 — Miller, Fred O., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival 2st+attic clapboard 48x43ft, shallow hip roof gable dormers, colossal Ionic portico double columns, brick chimney; photo white portico

Model: bespoke `pipeline/manual/05001540.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 285 m2, GERS `79e13f61-5898-4db3-a399-30116867894b`).
Eave 7.4 m, total 10.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx+5,b.cy,11.2); band2(b,7.0,7.45,'trim',0.16)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/05001540.py`; packet `models/oregon/by-gers/79e13f61-5898-4db3-a399-30116867894b/model.gltf` +
`metadata.json` (135118 bytes, sha256 0530e50bdaca…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: colossal Ionic portico + attic dormer moved from east side edge to south front edge8 (Sec7 south facade 48ft), azimuth to south front. Regenerated bespoke script; render3: render3. Verdict: Publishable.
