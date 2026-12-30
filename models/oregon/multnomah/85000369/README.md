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
lon: -122.67410595
lat: 45.52206652857143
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
anchor:
  lon: -122.67410595
  lat: 45.52206652857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e000000f2de07d627ab5ec035e4e9a6dec2464096c915832cab5ec073afdd87cdc246408be2b08f29ab5ec0a439b2f2cbc2464033ce95f727ab5ec0e5e6c017cbc24640fe4a427d26ab5ec033ccbf4ccac246401daf40f424ab5ec046f5317ac9c24640657be35a23ab5ec0f3e2699ec8c2464013b70a6220ab5ec0652eba06c7c24640a46c91b41bab5ec091a3ef24d8c24640f6306aad1eab5ec0b41776bdd9c24640ae64c74620ab5ec0072a3e99dac24640c4831c4a23ab5ec0a71bcd36dcc246401d9837e224ab5ec0656ebe11ddc24640f2de07d627ab5ec035e4e9a6dec24640
  bbox:
  - -122.6745918
  - 45.5216988
  - -122.673566
  - 45.5224198
  index_anchor_offset_m: 2.26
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
