---
nrhp_ref: '95001567'
nrhp_refs_all:
- '95001567'
name: Fish Creek Bay Boathouse
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Fish Creek Campground, W shore of Lake McDonald, Glacier NP
gers_id: cea477cf-0b47-4e84-a176-5d16dc55b6a1
status: finished
publishable: true
held_reason: null
lon: -113.9809284
lat: 48.5514486
eave_height_m: 5.14
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001567.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001567.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001567
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: OSM polygon (20.9x~10.7m, -18deg) followed for overall length/width/rotation,
    but its stepped north edge widens the rear ~40% whereas text+photo put the shed addition along the
    front 3/4 of the north elevation reaching the lakeside double doors; addition sculpted per text/photo
    inside the polygon bbox. Boundary text (~40x40ft) is smaller than polygon length; polygon kept as
    Overture-roo…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95001567.py
model_file: models/montana/flathead/models-by-gers/cea477cf-0b47-4e84-a176-5d16dc55b6a1.gltf
index: models/montana/flathead/index.yaml
---

# 95001567 — Fish Creek Bay Boathouse

Fish Creek Campground, W shore of Lake McDonald, Glacier NP, West Glacier, Flathead County, Montana.

Status **finished**. GERS `cea477cf-0b47-4e84-a176-5d16dc55b6a1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001567.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story wood-frame building oriented perpendicular to the lakeshore
- shed-roofed addition running 3/4 of the length of the north elevation
- Lapped horizontal siding covers all exterior walls
- front-gable roof covers the primary component; the shed-roof of the addition originates just under the eave of the north gable slope
- Metal sheeting covers all roof surfaces. Dimensional-lumber rafter ends are exposed. Both gable ends contain metal vents
- Boarded-over windows are symmetrically placed across both side elevations (two within the north elevation; three within the south elevation)

## Footprint mismatch

Moderate: OSM polygon (20.9x~10.7m, -18deg) followed for overall length/width/rotation, but its stepped north edge widens the rear ~40% whereas text+photo put the shed addition along the front 3/4 of the north elevation reaching the lakeside double doors; addition sculpted per text/photo inside the polygon bbox. Boundary text (~40x40ft) is smaller than polygon length; polygon kept as Overture-rooted.

## Gaps

- Heights photo-inferred; ML 5.14m is between eave and ridge and was set aside.
- Siding color weathered brown from B/W photos (no color stated); metal roof light gray per photo tone.
- Boat cradle/track (photo p.3) is site furniture, not modeled; beach slope not modeled (flat datum).
- Addition rear boarded door placed per text; rear addition wall unseen in photos.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
