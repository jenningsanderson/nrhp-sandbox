---
nrhp_ref: '82003724'
nrhp_refs_all:
- '82003724'
name: Boyd, Charles, Homestead Group
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: N of Bend at 20410 Rivermall Ave.
gers_id: 630ae842-344a-455b-b648-4900b6dfc838
status: held
publishable: false
held_reason: Group of 3 contributing buildings on one 103m2 rectangular footprint; single footprint cannot
  root ranch+bunk+ice houses, needs split/rematch
lon: -121.3032078
lat: 44.0839529
eave_height_m: 5.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003724.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003724.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003724
quality:
  verdict: held
  held_reason: Group of 3 contributing buildings on one 103m2 rectangular footprint; single footprint
    cannot root ranch+bunk+ice houses, needs split/rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Group of 3 contributing buildings on one 103m2 rectangular
    footprint; single footprint cannot root ranch+bunk+ice houses, needs split/rematch'
sculpt: sculpt.py
source_script: pipeline/manual/82003724.py
model_file: models/oregon/deschutes/models-by-gers/630ae842-344a-455b-b648-4900b6dfc838.gltf
index: models/oregon/deschutes/index.yaml
---

# 82003724 — Boyd, Charles, Homestead Group

N of Bend at 20410 Rivermall Ave., Bend, Deschutes County, Oregon.

Status **held** — held: Group of 3 contributing buildings on one 103m2 rectangular footprint; single footprint cannot root ranch+bunk+ice houses, needs split/rematch. GERS `630ae842-344a-455b-b648-4900b6dfc838`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003724.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Group of 3 contributing buildings on one 103m2 rectangular footprint; single footprint cannot root ranch+bunk+ice houses, needs split/rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Group of 3 contributing buildings on one 103m2 rectangular footprint; single footprint cannot root ranch+bunk+ice houses, needs split/rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003724 — Boyd, Charles, Homestead Group (Bend)**

Verdict: HELD — Group of 3 contributing buildings on one 103m2 rectangular footprint; single footprint cannot root ranch+bunk+ice houses, needs split/rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 3-building homestead group: 2st 16x26ft shingled ranch house gable roof brick chimney, bunk+ice houses; photo ensemble

Model: bespoke `pipeline/manual/82003724.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 103 m2, GERS `630ae842-344a-455b-b648-4900b6dfc838`).
Eave 5.4 m, total 7.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (porch_cols(b,FRONT,width_frac=0.5,h=2.5,depth=1.6,ncols=3)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/82003724.py`; packet `models/oregon/by-gers/630ae842-344a-455b-b648-4900b6dfc838/model.gltf` +
`metadata.json` (78206 bytes, sha256 884f0445e87d…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed (3-building group, one footprint); porch narrowed to 7ft kitchen porch, azimuth to ensemble front. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
