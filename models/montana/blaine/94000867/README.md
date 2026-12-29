---
nrhp_ref: '94000867'
nrhp_refs_all:
- '94000867'
name: Young Brothers Chevrolet Garage
state: montana
county: Blaine
county_slug: blaine
city: Chinook
address: 201 Pennsylvania St.
gers_id: 16ede446-4105-410c-810f-92010263de76
status: finished
publishable: true
held_reason: null
lon: -109.2327197
lat: 48.5936909
eave_height_m: 5.07
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000867.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000867.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000867
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: ML footprint is the whole merged L complex (~48x55m) including 1953+ metal
    rear additions extending south. Historic main block only modeled (59x140ft = 18.0x42.7m), occupying
    the north strip along the footprint east facade edge (19m) and north edge (42m), which fit the nominated
    dimensions; southern/rear footprint area left empty.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000867.py
model_file: models/montana/blaine/models-by-gers/16ede446-4105-410c-810f-92010263de76.gltf
index: models/montana/blaine/index.yaml
---

# 94000867 — Young Brothers Chevrolet Garage

201 Pennsylvania St., Chinook, Blaine County, Montana.

Status **finished**. GERS `16ede446-4105-410c-810f-92010263de76`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000867.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large (59' x 140') rectangular long-span, arched roof, stucco building with a relatively ornate, Mission style facade
- Four pilasters extend above the roof line, the center two topped by decorative caps
- Large symmetrical fixed showroom windows with smaller transom lights above
- Relief horizontal banding graces the facade above both doors and windows and along the upper edge of the curvilinear gable
- Along the north wall concrete pilasters are spaced at twelve-foot intervals
- The south side of the building is similar to the north except there is only one window

## Footprint mismatch

MAJOR: ML footprint is the whole merged L complex (~48x55m) including 1953+ metal rear additions extending south. Historic main block only modeled (59x140ft = 18.0x42.7m), occupying the north strip along the footprint east facade edge (19m) and north edge (42m), which fit the nominated dimensions; southern/rear footprint area left empty.

## Gaps

- Parapet/vault heights by photo proportion (side eave 4.6, vault crown 6.85, parapet 7.6, caps 8.3); Overture 5.07 treated as vault-mid
- 1935 rear addition roof sag not modeled; vault run continuous
- 1953/1978/early-1980s metal rear additions (L complex) not modeled
- Awning lettering omitted by design (striped awnings only); pole sign in photo not modeled
- South wall single window position approximate (text gives no bay)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
