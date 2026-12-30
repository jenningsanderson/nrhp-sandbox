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
lon: -122.70404594666667
lat: 45.508904273333336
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
anchor:
  lon: -122.70404594666667
  lat: 45.508904273333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001e00000063a8d4360fad5ec0222125d126c14640468f29690fad5ec0c803368c27c146400f5f268a10ad5ec051d3d3ec26c1464039549d1f10ad5ec099cd887725c1464057f77e5910ad5ec0ffdab05c25c1464051ad742d10ad5ec035acf3b924c146409811836511ad5ec0eeff2d1224c1464074f684db10ad5ec054b7692222c14640e0956e5c10ad5ec02a94e06822c146408d3bef1010ad5ec0e35de45421c14640c9fa17520fad5ec024a996be21c1464010c182450fad5ec09cc58b8521c14640d43208620fad5ec0660eee7321c14640bdab1e300fad5ec06023a4c920c146402eda2d130fad5ec096da41db20c1464087c66efa0ead5ec03143e38920c146408e16b1990dad5ec07e22aa4b21c14640465046a60dad5ec0fbcdc47421c14640ac1853550dad5ec036b863a021c146403a4668ba0dad5ec053f9e81e23c1464076bdd98b0dad5ec01e705d3123c14640ed7a0ed10dad5ec088f2052d24c1464082db24500ead5ec0b2158fe623c14640931804560ead5ec0eed11bee23c14640102043c70ead5ec02283818c25c1464016f71f990ead5ec0bd7559a725c14640e16d94ab0ead5ec0465964e025c146400abf2f890ead5ec07b1002f225c146405e19afd40ead5ec0c246fe0527c1464063a8d4360fad5ec0222125d126c14640
  bbox:
  - -122.7041868
  - 45.5088055
  - -122.7039388
  - 45.5090194
  index_anchor_offset_m: 3.78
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
