---
nrhp_ref: '91001551'
nrhp_refs_all:
- '91001551'
name: Haseltine, William A., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3231 NE. U. S. Grant Pl.
gers_id: d2004ee6-3c29-4d4a-b546-72a5a1567b62
status: finished
publishable: true
held_reason: null
lon: -122.63220785
lat: 45.53804415
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001551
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
source_script: pipeline/manual/91001551.py
model_file: models/oregon/multnomah/models-by-gers/d2004ee6-3c29-4d4a-b546-72a5a1567b62.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63220785
  lat: 45.53804415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000348e475f77a85ec0b3ddf3b2dcc44640118dee2076a85ec0895e46b1dcc446401e2ad72574a85ec03660ebaddcc44640366ca52174a85ec03981446ee1c44640f32e281d76a85ec08d7f9f71e1c44640524e6a1e76a85ec0ab9e82b2dfc44640764fc35c77a85ec0d51d30b4dfc44640348e475f77a85ec0b3ddf3b2dcc44640
  bbox:
  - -122.6322859
  - 45.5379846
  - -122.6320881
  - 45.53813
  index_anchor_offset_m: 2.18
---

# 91001551 — Haseltine, William A., House

3231 NE. U. S. Grant Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d2004ee6-3c29-4d4a-b546-72a5a1567b62`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001551.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001551 — Haseltine, William A., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Georgian Colonial 2st composition-shingle, hip roof central pediment fanlight, symmetrical shutters, brick terrace; photo symmetrical front

Model: bespoke `pipeline/manual/91001551.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 212 m2, GERS `d2004ee6-3c29-4d4a-b546-72a5a1567b62`).
Eave 6.8 m, total 9.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx-5,b.cy,10.4); chimney_at(b,b.cx+5,b.cy,10.4); porch_cols(b,FRONT,width_frac=0.3,h=3.0,depth=1.6,ncols=2)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91001551.py`; packet `models/oregon/by-gers/d2004ee6-3c29-4d4a-b546-72a5a1567b62/model.gltf` +
`metadata.json` (126027 bytes, sha256 969a9dd93518…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: duplicate entry arch glass slab narrowed behind portico, azimuth to front 3/4. Regenerated bespoke script; render3: render3. Verdict: Publishable.
