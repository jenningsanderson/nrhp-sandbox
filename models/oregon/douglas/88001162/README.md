---
nrhp_ref: '88001162'
nrhp_refs_all:
- '88001162'
name: First Presbyterian Church of Roseburg
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 823 SE Lane St.
gers_id: 4497c044-e128-4511-8b73-53cedea42372
status: finished
publishable: true
held_reason: null
lon: -123.34578351111112
lat: 43.206882155555554
eave_height_m: 7.8
total_height_m: 13.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001162
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/88001162.py
model_file: models/oregon/douglas/models-by-gers/4497c044-e128-4511-8b73-53cedea42372.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.34578351111112
  lat: 43.206882155555554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000cd83aa871ed65ec031314c5c7d9a454060c1470e22d65ec06b573211809a454017de9b9523d65ec0d8333ad67b9a4540e26b19ba23d65ec02d66df707a9a45405943f34a23d65ec0aaa16879799a4540244d727621d65ec0abd5b210789a45406c1679a320d65ec093c1f638789a4540dea3480820d65ec06984c833799a4540cd83aa871ed65ec031314c5c7d9a4540
  bbox:
  - -123.3459306
  - 43.2067891
  - -123.3456134
  - 43.2070333
  index_anchor_offset_m: 5.17
---

# 88001162 — First Presbyterian Church of Roseburg

823 SE Lane St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `4497c044-e128-4511-8b73-53cedea42372`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001162.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Tower plan positions approximated from footprint vertices/edges + photos; stained-glass leading not modelled
- Render1 check: tower/hip proportions vs photo

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001162 First Presbyterian Church of Roseburg — publishable**

Manual bespoke sculpt (`pipeline/manual/88001162.py`) from nomination Text read (Section 7/5) + Photos viewed (pdftoppm sheets), Overture footprint/GERS rooted via `_oregon_builder`/`_oregon_finish`. No generic generator, no photo textures, no NPS fetch (cached PDFs in `conflation/oregon/cache/`).

### Evidence
1909 Late Gothic Revival red brick/grey concrete, 58x70 ft hip roof, rounded corners, parapet gables, 3-story NE battlemented bell tower, 2-story east stair tower, pointed-arch stained glass, buttresses, watertable belt.

### Render-vs-photo iteration (2)
- Render1: render1 viewed vs nomination photos.
- Render2: render2 viewed; fixes: Render1 az35 hid Lane facade; render2 az145 (photo-2 viewpoint), hip ridge lowered 10.3->9.7, buttresses widened/attached. Tower positions from footprint vertices/edges.

### Gaps
See metadata.json `bestModel.gaps`/`evidence`, held flag and height note. Independent review completed (render3, below).

### Independent review (iteration 3, 2026-12-27)
Reviewer did not sculpt this model. Cache Text read, Photos viewed, render2/script/REVIEW/metadata checked. Largest discrepancy fixed: Buttresses overlapped window bays as detached posts and parapet gables sat as small dormers on the roof slope; photos 1/3 show stepped pier buttresses between bays and wall-plane parapet gables rising through the eave with bull's-eyes. Moved buttresses to t=.3/.5/.7, stepped with weatherings; enlarged parapet gables (5.4m wide, peak 10.7m, bull's-eye glass); muted stained glass. Render3 viewed: gable/buttress rhythm matches north elevation.
- Render3: render3 viewed vs nomination photos.
- Verdict: **publishable**.
