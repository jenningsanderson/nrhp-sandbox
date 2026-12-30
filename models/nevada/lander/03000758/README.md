---
nrhp_ref: 03000758
name: St. Augustine's Catholic Church
state: nevada
county: lander
city: Austin
address: 113 Virginia St.
gers_id: 548a37a4-2382-42a1-bfed-03b38d67ef12
overture_version: 1
status: finished
held_reason: null
lon: -117.07068735
lat: 39.4932079
eave_height_m: 7.0
total_height_m: 22.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000758
sculpt: sculpt.py
anchor:
  lon: -117.07068735
  lat: 39.4932079
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000073124a5f88445dc0dcf698a322bf4340fd01c57e85445dc0d3d050ed1dbf4340632c2ee983445dc01faadf3b20bf4340d93cb3c986445dc029d027f224bf434073124a5f88445dc0dcf698a322bf4340
  bbox:
  - -117.0708235
  - 39.4931008
  - -117.0705512
  - 39.493315
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000758 — St. Augustine's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; spire height from 1886 Sanborn 75ft in nomination. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1866 NW-facing one-story nave American-bond brick on granite basement, front-gable corrugated metal roof decorative rafter ends, centered three-story entry/belfry tower tall octagonal spire cross (1886 Sanborn 75ft), round-arched paired tower windows, lancet belfry louvers, flanking secondary entries, side tall paired 6/6 segmental windows blue/amber glass (4 SW,3 NE+sacristy), ca1900 rear sacristy shed, rear round stained-glass window + ridge cross, 7-bay basement SW. Photos 1-3 viewed.

## Match decision

Chosen GERS `548a37a4-2382-42a1-bfed-03b38d67ef12` v1, score 61.5, dist 1.4 m,
area 250.7 m², sources OpenStreetMap. score 61.5 name-sim0.92 dist1.4m margin44.5; 11.4x21.9m nave+tower.
Anchor = footprint ring vertex-mean (-117.07068735, 39.4932079), never the NRHP point
(-117.07064536699994, 39.49308803400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.4×21.9 m block on footprint axes
   (u at 43.5°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 22.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 03000758 St. Augustine's Catholic Church

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Side windows are single wide arches instead of tall paired 6/6 segmental windows (4 SW / 3 NE), and basement bays are modeled on one side only; tower/sacristy protrude beyond the nave rectangle.
footprintProblem: none

## Assessment
Centered three-story tower with tall octagonal spire+cross at Sanborn height, flanking entries, paired tower arches, lancet belfry, rear round window, ridge cross and sacristy match Photos 1-2; brick/light corrugated roof correct.

## Regression / detail checks
Window regularity: side bays evenly spaced but pairing lost. Silhouette: spire+cross and ridge cross correct, no invented dormers; decorative rafter ends absent.

## Fix instructions
Optional: split side windows into paired sash, add NE basement/sacristy bays and rafter-end detail.
