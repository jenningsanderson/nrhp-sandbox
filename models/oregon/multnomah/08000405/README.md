---
nrhp_ref: 08000405
nrhp_refs_all:
- 08000405
name: Jorgensen, Victor H. and Marta, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2643 SW. Buenavista Dr.
gers_id: e435142a-9591-4f8d-88e0-7603d5af7d12
status: finished
publishable: true
held_reason: null
lon: -122.7040934
lat: 45.5089112
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000405
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/08000405.py
model_file: models/oregon/multnomah/models-by-gers/e435142a-9591-4f8d-88e0-7603d5af7d12.gltf
index: models/oregon/multnomah/index.yaml
---

# 08000405 — Jorgensen, Victor H. and Marta, House

2643 SW. Buenavista Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e435142a-9591-4f8d-88e0-7603d5af7d12`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000405.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Split levels/rear modern elevations not modelled
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08000405 — Jorgensen, Victor H. and Marta, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/08000405-Text.pdf`, `08000405-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Spanish Colonial Revival/Moderne Brookman, hand-troweled stucco cedar-shingle cross-gable roof, faces west appears 1.5st street split-level six levels, long side-gable volume cross-gables largest garage projecting front dividing entrance/auto sections, entrance courtyard; photos west stucco gables garage wing chimney

Model: bespoke `pipeline/manual/08000405.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 242 m2, GERS `e435142a-9591-4f8d-88e0-7603d5af7d12`).
Eave 4.6 m, total 7.0 m, roof `gable_par`, floors/opening rows 1,
front azimuth ~270deg. Features written in script: porch, chimney1, dormer1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Split levels/rear modern elevations not modelled. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/08000405.py`; packet `models/oregon/by-gers/e435142a-9591-4f8d-88e0-7603d5af7d12/model.gltf` +
`metadata.json` (89359 bytes, sha256 f41ba415836e…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/08000405-Text.pdf`), nomination photos viewed (`08000405-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: largest cross-gable houses garage projecting from front with round window (Sec7/photo); front garage gablet and round window added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
