---
nrhp_ref: '82003721'
nrhp_refs_all:
- '82003721'
name: Pi Beta Phi Sorority House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 3002 NW Harrison Blvd.
gers_id: 6f5ba624-3418-4096-8ffc-6661167133b6
status: finished
publishable: true
held_reason: null
lon: -123.28502118421052
lat: 44.5715211368421
eave_height_m: 7.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003721.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003721.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003721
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
source_script: pipeline/manual/82003721.py
model_file: models/oregon/benton/models-by-gers/6f5ba624-3418-4096-8ffc-6661167133b6.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.28502118421052
  lat: 44.5715211368421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000f2d9f0aa3dd25ec04c3041b22549464093baaea93dd25ec0b82eebb424494640231faadf3bd25ec0c96bcaba244946404d9e57e13bd25ec082e7dec32549464064b213b93bd25ec082e7dec32549464059912cbb3bd25ec02882380f27494640a62e74803bd25ec0bc410f1027494640b86b53863bd25ec0d862b7cf2a494640da21591b3ed25ec008e753c72a49464010c2ed1a3ed25ec0b5bae69f2a494640f12fdd7f3fd25ec0ccfcb49b2a4946405d70067f3fd25ec0c10c7cfb29494640d32a9f8a40d25ec06e0e21f829494640b5ccd88640d25ec0152bb4bd2749464098fe80623fd25ec069290fc12749464039df3e613fd25ec06f48a3022749464057433dd83dd25ec0ecc5ab0727494640636424d63dd25ec04c3041b225494640f2d9f0aa3dd25ec04c3041b225494640
  bbox:
  - -123.2851893
  - 44.5714327
  - -123.2848817
  - 44.571619
  index_anchor_offset_m: 4.39
---

# 82003721 — Pi Beta Phi Sorority House

3002 NW Harrison Blvd., Corvallis, Benton County, Oregon.

Status **finished**. GERS `6f5ba624-3418-4096-8ffc-6661167133b6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003721.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Wavy thatch-effect shingles flat colour
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003721 — Pi Beta Phi Sorority House (Corvallis)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/82003721-Text.pdf`, `82003721-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: French Provincial sorority 3.5st rectangular oriented north Harrison Blvd, steep-sided high hipped roof wall dormers eave lines wrought-iron crest, rough off-white brick running bond dentillated belt ground story, entrance recessed round portal arch dentillated surround, massive end chimney corbelled cap cartouche, 12-pane casements; photos north/east steep hip brick dormers chimney

Model: bespoke `pipeline/manual/82003721.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 354 m2, GERS `6f5ba624-3418-4096-8ffc-6661167133b6`).
Eave 7.2 m, total 12.0 m, roof `hip`, floors/opening rows 3,
front azimuth ~0deg. Features written in script: dormer3, crest, chimney2, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Wavy thatch-effect shingles flat colour. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/82003721.py`; packet `models/oregon/by-gers/6f5ba624-3418-4096-8ffc-6661167133b6/model.gltf` +
`metadata.json` (410490 bytes, sha256 d227a5b61745…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/82003721-Text.pdf`), nomination photos viewed (`82003721-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating front cresting moved to ridge, round portal arch entrance and massive end chimney (Sec7/photo) added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
