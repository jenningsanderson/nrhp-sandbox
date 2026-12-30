---
nrhp_ref: '80002436'
nrhp_refs_all:
- '80002436'
name: Fire House No. 2
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 201 E. 30th St.
gers_id: a883e83d-249a-4357-93d2-39f04ceefc7f
status: finished
publishable: true
held_reason: null
lon: -108.50404461999999
lat: 45.77749662
eave_height_m: 5.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002436.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002436.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002436
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture/OSM footprint 6.5x6.9m is far too small for photographed building;
    sculpted evidence form 12.0x21.0m at footprint centroid with footprint axes, parapet 8.4m vs area-default
    5.0m. Provisional match needs re-join review.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002436.py
model_file: models/montana/yellowstone/models-by-gers/a883e83d-249a-4357-93d2-39f04ceefc7f.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50404461999999
  lat: 45.77749662
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000004fa26f1c42205bc0eb93371b86e34640490d124743205bc0f156a71485e346407fb0428042205bc04c32175d83e346408545a05541205bc0456fa76384e346404fa26f1c42205bc0eb93371b86e34640
  bbox:
  - -108.5041063
  - 45.7774464
  - -108.5039877
  - 45.7775301
  index_anchor_offset_m: 0.95
---

# 80002436 — Fire House No. 2

201 E. 30th St., Billings, Yellowstone County, Montana.

Status **finished**. GERS `a883e83d-249a-4357-93d2-39f04ceefc7f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002436.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story, full basement, red brick building
- pressed tin cornice and cast stone ornament decorate the exterior
- removal of the front bifolding garage doors and the openings filled with concrete block and windows
- massing of narrow double hung sash windows on the front facade in a closely spaced pattern and framed by a continuous pannelled sill and paired-bracket cornice
- parapet above the cornice is capped with a stone edge that runs the perimeter of the building as does the cornice
- windows on the second floor levels are divided into groupings by an ornamental cast stone

## Footprint mismatch

MAJOR: Overture/OSM footprint 6.5x6.9m is far too small for photographed building; sculpted evidence form 12.0x21.0m at footprint centroid with footprint axes, parapet 8.4m vs area-default 5.0m. Provisional match needs re-join review.

## Gaps

- FOOTPRINT MISMATCH (major): Overture/OSM polygon 6.5x6.9m cannot contain photographed 2-bay front + long garage/stable block; evidence dimensions 12.0x21.0m estimated from bay/window scale, centroid+axes retained, provisional match needs re-join review.
- Height inferred from photo proportions; manifest area-default 5.0m rejected for 2-story apparatus building.
- Side-door side conflict: text southwest, photo p.3 (NW elevation) shows canopied door on north wall; modelled north per photo.
- Rear (east) elevation unseen; windows/chimney from p.5 roofline, fenestration inferred.
- Infilled bays modelled as boarded/block panels with windows per 1979 photos, not original bifolding doors.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
