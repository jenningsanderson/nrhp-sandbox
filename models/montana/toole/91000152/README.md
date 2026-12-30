---
nrhp_ref: '91000152'
nrhp_refs_all:
- '91000152'
name: US Customs Building
state: montana
county: Toole
county_slug: toole
city: Sweetgrass
address: I-15 just S of US--Canada border
gers_id: 4de21dad-cfab-45a2-ad1f-7505e905de0a
status: finished
publishable: true
held_reason: null
lon: -111.95943878571428
lat: 48.998150371428565
eave_height_m: 5.0
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000152
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR/PARTIAL: Overture polygon 17.4x11.5m is the main block only; the two four-car
    garage wings are absent. Model sculpts full evidence form extending ~14m north and south beyond the
    polygon (total ~45.4m N-S), rear-flush per text/photo p.3; not fabricated to fit polygon.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000152.py
model_file: models/montana/toole/models-by-gers/4de21dad-cfab-45a2-ad1f-7505e905de0a.gltf
index: models/montana/toole/index.yaml
anchor:
  lon: -111.95943878571428
  lat: 48.998150371428565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000121db8b967fd5bc0d6a71c93c57f48407755568968fd5bc0eee9ea8ec57f484000dd3c7a68fd5bc021f6f873c07f48400c01c0b167fd5bc074f45377c07f48402b20a3f265fd5bc0d92f8e80c07f48406df8270266fd5bc03ce3569cc57f4840121db8b967fd5bc0d6a71c93c57f4840
  bbox:
  - -111.9595054
  - 48.9980607
  - -111.9593474
  - 48.9982181
  index_anchor_offset_m: 1.51
---

# 91000152 — US Customs Building

I-15 just S of US--Canada border, Sweetgrass, Toole County, Montana.

Status **finished**. GERS `4de21dad-cfab-45a2-ad1f-7505e905de0a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000152.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Dutch Colonial Revival style, with gambrel roof and gables that run in a northsouth direction, while the building front looks west
- ten, wooden gable-roofed dormers on second floor, five projecting from each side of the roof
- Two false chimneys rise out of both ends of the roof
- corners on the building and its adjoining garages are solidly joined with brick quoining
- two, four-car garage wings extending out of either gabled end, running northsouth, the rear of the garages being flush with the rear of the main building
- four doorways on each garage have round, segmented brick arches, that are all connected in a continuing series of brick support columns

## Footprint mismatch

MAJOR/PARTIAL: Overture polygon 17.4x11.5m is the main block only; the two four-car garage wings are absent. Model sculpts full evidence form extending ~14m north and south beyond the polygon (total ~45.4m N-S), rear-flush per text/photo p.3; not fabricated to fit polygon.

## Gaps

- Garage wing length/depth by photo proportion vs main block (wings absent from footprint); wing front setback interpreted
- Heights by photo proportion; manifest area-default 5.0/6.6m rejected as too low for 2 stories + gambrel + dormers
- 1986 metal addition rear of north garage (photo p.1, incompatible per text) not modelled
- Removed 1956 automobile canopy not modelled (gone at listing)
- Slope/basement grade change approximated with elevated rear door + exposed rear basement, flat base

## Judge / review summary

_No judge/review summary recorded in index.yaml._
