---
nrhp_ref: '93000385'
name: Soda Springs City Hall
state: idaho
county: caribou
city: Soda Springs
address: 109 S. Main St.
gers_id: 8cda659f-b8ea-4805-85e6-2ee03be0aa2e
overture_version: 1
status: finished
held_reason: null
lon: -111.6032599
lat: 42.656630675
eave_height_m: 4.8
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000385
sculpt: sculpt.py
anchor:
  lon: -111.6032599
  lat: 42.656630675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000003869b429de65bc0827f00080e5445401bc8693e9de65bc0838b70ee0a544540c315ab619ae65bc02a8826f50a5445401c19f55a9ae65bc0a0c6bdf90d54454003869b429de65bc0827f00080e544540
  bbox:
  - -111.6033484
  - 42.6565836
  - -111.6031711
  - 42.6566782
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000385 — Soda Springs City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself
and `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: reassigned match after rejecting the fire-additions
footprint; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1902 one-story-plus-basement random-rubble lava-rock (basalt) hall by Sam
Gagon at 109 S. Main St., narrow west front to Main Street: single central
entrance flanked by a window each side, main level elevated ~3 ft above
grade approached by a later concrete porch/steps, lava-rock belt course
capped with cement at main-floor level, double-hung 1/1 wooden sash headed
by segmental brick arches at main level and basement. Stepped "boomtown"
false front above the first level covering the west gable end: pressed-metal
face molded to replicate rock-faced stone with even square jointing, capped
with wooden moldings in a simple cornice. Gabled roof now metal (originally
wood shingles), ridge running east behind the false front, chimney on the
ridge. Photos viewed: west elevation (camera facing northeast) and
north/west elevations (camera facing southeast), 12 Aug 1992. The 1950
brick fire/ambulance addition and 1978 addition at the east end and the
later south awning are not modelled; only the 1902 hall is.

## Match decision

Chosen GERS `8cda659f-b8ea-4805-85e6-2ee03be0aa2e` v1, score 36.2,
dist 3.8 m, area 148.7 m², sources OpenStreetMap — the narrow west front
(10.3 m) at 109 S. Main, 14.4 m deep east, matching the Section 7
"narrow side to the front" description. REJECTED point-in-footprint top
candidate `89f1eba7-8c06-4156-8b23-ae02e42a4236` v2 (score 104.2,
374.5 m², named "Soda Springs Fire Department Station 1"): that is the
newer 1950/1978 fire additions east of the hall, not the 1902 building.
Also rejected name-exact `7bed108e` (510.4 m², 247.6 m south — the
present-day city hall) and the library/post-office name-similarity hits.
Anchor = footprint ring vertex-mean (-111.6032599, 42.656630675), never
the NRHP point (-111.60312468599994, 42.65667122200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.3×14.4 m lava-rock block on footprint axes
   (u at 90°, +u north, front facade at +v/west), metal gable roof with
   east-west ridge, stepped pressed-metal false front over the west gable
   (raised centre, lower side steps).
2. Openings/features: cement-capped belt course at the raised main floor,
   central west door with transom flanked by segmental-arch sash, basement
   sash, four-bay north rhythm from the photo, ridge chimney.
3. Refinement: false-front cornice moldings and pressed-metal joint
   banding, eave band, concrete porch and steps, plaque over the entrance,
   south basement-exit enclosure, ridge vent.

Heights eave 4.8 m / total 7.7 m (false front 7.6 m, ridge 6.9 m, chimney
7.7 m) from photo proportion and the documented ~3 ft raised main level;
no Overture height on the chosen footprint (see sculpt.py SPEC note).
Wall [0.20, 0.19, 0.18, 1] dark basalt, roof [0.58, 0.60, 0.61, 1]
galvanized metal, accent [0.42, 0.20, 0.15, 1] brick arches, texture
stone. Segmental arches are approximated by the library arch opening.
South/east elevations are undocumented in the photos and follow the
documented north/west rhythm; lettering not modelled. Mapillary not
used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 93000385

Independent critical judge (did not sculpt this model). Compared candidate
renders (pipeline/render_gltf_png.py plus multi-view render of candidate.gltf,
west / north-west / south-west / east) and sculpt.py geometry/materials
against nomination Section 7 and the Photos PDF sheet (west elevation and
north/west elevations, 12 Aug 1992) in the cache-wave1-additions evidence
cache. Note: the stock renderer's painter ordering and default wall colour
obscure some openings; wall material scored from the embedded stone texture
and sculpt.py WALL/ROOF/ACCENT constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Rectangular 1/1 double-hung sash with shallow light segmental brick-arch headers are modelled as tall pointed/round-arch brown openings with no sash division; two further sash are invented on the east rear wall where the 1950 fire addition abuts.
footprintProblem: none

Reassigned 10.3x14.4 m footprint is convincing: narrow west front at
109 S. Main St. with depth running east, while the rejected larger
point-in-footprint candidate is the 1950/1978 fire additions Section 7
places at the east end. One-story-plus-basement lava-rock block, raised
main level with cement-capped belt course, central west door flanked by a
window each side, concrete porch/steps, four-bay north rhythm with basement
sash, stepped pressed-metal boomtown false front (raised centre, lower side
steps, cornice moldings) covering the west gable, light metal gable roof
with east-west ridge, ridge chimney and small east ridge vent, plaque over
the entrance, and the south basement-exit enclosure all match Section 7 and
the photos; the later east additions and south awning are documented as
out of scope. Deductions: ridge (6.9 m) stands well above the false-front
side steps (6.1 m) where the north photo shows the ridge meeting the front
near side-step height; the dark wall texture is regular coursed block, not
random-rubble lava rock, and the even square jointing that belongs to the
pressed-metal false front is instead suggested by three brown horizontal
stripes; brick-red accent is overused for window infill, plaque, and
banding; south/east opening rhythms are undocumented inference.
