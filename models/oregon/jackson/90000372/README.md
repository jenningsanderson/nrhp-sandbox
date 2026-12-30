---
nrhp_ref: '90000372'
nrhp_refs_all:
- '90000372'
name: Driver, E. Raymond, House
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 4140 Old Stage Rd.
gers_id: 8fad5d16-3f00-4d80-948f-16b9162b0cdf
status: finished
publishable: true
held_reason: null
lon: -122.9564445904762
lat: 42.37763395714286
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000372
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
source_script: pipeline/manual/90000372.py
model_file: models/oregon/jackson/models-by-gers/8fad5d16-3f00-4d80-948f-16b9162b0cdf.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.9564445904762
  lat: 42.37763395714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000d1b6f52e39bd5ec02dfbbf3456304540deb29eb536bd5ec064ecdf5053304540797764ac36bd5ec005e4a6615330454079bf1b1c36bd5ec029780ab95230454091a5c5cf35bd5ec094707c4853304540689f7d9b34bd5ec029649de0513045401ba9adc733bd5ec0e79ce96f53304540a9a514cf34bd5ec04643c6a354304540c74b924234bd5ec069ff03ac5530454050d0dcf934bd5ec03f94c3825630454068cd8fbf34bd5ec0689da7f056304540a9fe9cdd35bd5ec0cd76853e58304540568d148035bd5ec0e49eaeee58304540267ca5e235bd5ec08b259b6159304540974bf44336bd5ec0cd00bcaa58304540ea8bce4337bd5ec05b2b35d65930454037267acf37bd5ec061eea4cf583045406cdd17e137bd5ec0eaa39de4583045402bd4e47338bd5ec0a36da1d057304540013e2e6038bd5ec0f138fbb957304540d1b6f52e39bd5ec02dfbbf3456304540
  bbox:
  - -122.9566152
  - 42.3774987
  - -122.9562854
  - 42.3777416
  index_anchor_offset_m: 2.09
---

# 90000372 — Driver, E. Raymond, House

4140 Old Stage Rd., Central Point, Jackson County, Oregon.

Status **finished**. GERS `8fad5d16-3f00-4d80-948f-16b9162b0cdf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000372.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Guest house separate not modelled; shutters omitted
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000372 — Driver, E. Raymond, House (Central Point)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/90000372-Text.pdf`, `90000372-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Period Colonial 2st rectangular 87x34ft wood shingle siding gable roof metal re-cover oxidized, symmetrical small-paned windows shutters fanlights sidelights pilasters, south facade recessed entrance pilasters entablature elliptical leaded transom, brick chimneys north+south end addition, boxed cornices fretwork; photos south shingle facade metal gable entrance oval window

Model: bespoke `pipeline/manual/90000372.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 364 m2, GERS `8fad5d16-3f00-4d80-948f-16b9162b0cdf`).
Eave 6.4 m, total 9.2 m, roof `gable_par`, floors/opening rows 2,
front azimuth ~180deg. Features written in script: pediment, chimney2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Guest house separate not modelled; shutters omitted. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90000372.py`; packet `models/oregon/by-gers/8fad5d16-3f00-4d80-948f-16b9162b0cdf/model.gltf` +
`metadata.json` (145802 bytes, sha256 664faa13faea…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000372-Text.pdf`), nomination photos viewed (`90000372-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: pediment was at eave; Sec7/photo entrance is recessed with pilasters/entablature and elliptical transom/oval window - eave pediment removed, entrance entablature and oval window added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
