---
nrhp_ref: '91000134'
nrhp_refs_all:
- '91000134'
name: Swigert, Ernest G., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 720 NW. Warrenton Terr.
gers_id: 6ff6efce-ee2d-483b-87b5-a18321882fb4
status: finished
publishable: true
held_reason: null
lon: -122.713403925
lat: 45.528102168749996
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000134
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
source_script: pipeline/manual/91000134.py
model_file: models/oregon/multnomah/models-by-gers/6ff6efce-ee2d-483b-87b5-a18321882fb4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.713403925
  lat: 45.528102168749996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000100000007a1e3757a8ad5ec05ffde95097c34640211bed5da8ad5ec064ce8eaf98c3464093077d44a7ad5ec0f38876ba98c346406988cf42a7ad5ec022abb6f699c3464057900b73a7ad5ec01ca6c7009ac3464010b3976da7ad5ec02868ee7c9ac346400aaea877a7ad5ec081f56ee29ac34640e0a128d0a7ad5ec05171d2ea9ac3464098dbbddca7ad5ec0457b61d79bc346401a9afc60aaad5ec0aab69be09bc346406d985764aaad5ec0e80e07ae97c34640c10c7cfba9ad5ec03b0d62b197c34640325294f0a9ad5ec0d1ec157195c346402df7b825a8ad5ec078e9cb7795c3464086fa021fa8ad5ec01e3c6e5397c346407a1e3757a8ad5ec05ffde95097c34640
  bbox:
  - -122.7135249
  - 45.5279981
  - -122.7133338
  - 45.5281945
  index_anchor_offset_m: 5.1
---

# 91000134 — Swigert, Ernest G., House

720 NW. Warrenton Terr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `6ff6efce-ee2d-483b-87b5-a18321882fb4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000134.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000134 — Swigert, Ernest G., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival 2.5st weatherboard, bilateral symmetry, gable roof+dormers, fanlight, brick chimneys, shutters, central portico; photo west front+garage wing

Model: bespoke `pipeline/manual/91000134.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 246 m2, GERS `6ff6efce-ee2d-483b-87b5-a18321882fb4`).
Eave 6.2 m, total 9.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.35,w=1.8,h0=6.0,h=8.4); gablet(b,FRONT,t=0.65,w=1.8,h0=6.0,h=8.4)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000134.py`; packet `models/oregon/by-gers/6ff6efce-ee2d-483b-87b5-a18321882fb4/model.gltf` +
`metadata.json` (127921 bytes, sha256 323c40084720…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: azimuth to west front 3/4; second brick chimney, portico emphasised. Regenerated bespoke script; render3: render3. Verdict: Publishable.
