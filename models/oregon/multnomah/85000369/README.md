---
nrhp_ref: '85000369'
nrhp_refs_all:
- '85000369'
name: Multnomah Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 319 SW Pine
gers_id: 7bde34c4-969e-42d9-9b1e-2dbff8c4f455
status: finished
publishable: true
held_reason: null
lon: -122.6740789
lat: 45.5220592
eave_height_m: 29.5
total_height_m: 30.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000369
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable, held=false preserved. Full-block 61.9m footprint
    = text 200x200ft; S wings/courts/balconies now read in render3 vs Photo 1. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85000369.py
model_file: models/oregon/multnomah/models-by-gers/7bde34c4-969e-42d9-9b1e-2dbff8c4f455.gltf
index: models/oregon/multnomah/index.yaml
---

# 85000369 — Multnomah Hotel

319 SW Pine, Portland, Multnomah County, Oregon.

Status **finished**. GERS `7bde34c4-969e-42d9-9b1e-2dbff8c4f455`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000369.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture footprint solid square - M light courts shown as recess panels+balconies on envelope, not true cut-outs; corbelled ornament simplified to bands/pilaster rhythm
- Independent review render2->3: 2-story base dark brown -> tan brick like shaft (text/photo Photo 1); roof lightened/inset further; bowed balconies shrunk r1.55->1.15; light-court recesses shaded court colour. Render2 (S-wing view, dark base/roof) viewed and confirms diagnosis. Remaining: M light courts are recess panels on solid envelope, not true cut-outs (labelled); court window clusters overlap wing rhythm.

## Judge / review summary

Review verdicts: Verdict: Publishable, held=false preserved. Full-block 61.9m footprint = text 200x200ft; S wings/courts/balconies now read in render3 vs Photo 1. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000369 Multnomah Hotel (Portland) — MANUAL REVIEW**

Publishable (held=false). GERS 7bde34c4-969e-42d9-9b1e-2dbff8c4f455, 3,848 m² full 200×200 ft block, heightM 30.4 / 9 floors adopted.
Evidence: nomination Text read: 1911 American Renaissance, 9-story M-shaped tan brick over 2-story base, base/shaft/capital, corbelled-brick ornament, E/W paired 1/1 shaft windows, capital pilasters/grouped windows, N/S singles flanking recessed porch bay per wing, bowed balconies S + centre N, Pine St storefronts. Photos viewed (pp.1,3,5,7): historic exterior 3 wings + light courts + balconies + base storefronts + cornice; lobby interior not modelled.
Iterations: render1 AZ showed E long face, balconies/courts only on side face; render2 AZ=-55 to show S wing/court/balcony elevation vs photo p.1.
Gaps: Overture footprint is solid square — M light courts shown as dark recess panels + balcony prisms on the envelope, not true cut-outs (labelled in metadata); corbelled ornament simplified to bands/rhythm.

### INDEPENDENT REVIEW (render3)
Reviewer did not sculpt. Cache Text re-read; Photos viewed where digitized, labelled SHPO substitute re-read where cache .bad (photos NOT viewed there). Render2/script/REVIEW/metadata checked.
Largest fix: 2-story base dark brown -> tan brick like shaft (text/photo Photo 1); roof lightened/inset further; bowed balconies shrunk r1.55->1.15; light-court recesses shaded court colour. Render2 (S-wing view, dark base/roof) viewed and confirms diagnosis.
Verdict: Publishable, held=false preserved. Full-block 61.9m footprint = text 200x200ft; S wings/courts/balconies now read in render3 vs Photo 1.
Remaining gaps: M light courts are recess panels on solid envelope, not true cut-outs (labelled); court window clusters overlap wing rhythm.
Iterations: 3. Renders: render1, render2, render3.
