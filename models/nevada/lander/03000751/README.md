---
nrhp_ref: 786921
name: Austin Methodist Church
state: nevada
county: lander
city: Austin
address: 135 Court St.
gers_id: 891e153b-2baa-415c-a3bb-42e693eeea77
overture_version: 1
status: finished
held_reason: null
lon: -117.06927606666666
lat: 39.491928566666665
eave_height_m: 5.2
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000751.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000751.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000751
sculpt: sculpt.py
anchor:
  lon: -117.06927606666666
  lat: 39.491928566666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009225732c6f445dc07d8e345df4be43401c15ee4b6c445dc0c82d41a1f9be43401b99ec446e445dc097e5eb32fcbe43404354e1cf70445dc06f78e68af7be434044cd469d6f445dc0b23f9afbf5be43409122d7f26f445dc08e0d935ff5be43409225732c6f445dc07d8e345df4be4340
  bbox:
  - -117.0693855
  - 39.4918324
  - -117.0691099
  - 39.4920715
publishable: true
footprint_problem: wrong-shape
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: 0bac3fe3-caab-4311-83b3-87f77c82dec6
  rejudge_agent: da7eafb2-b058-4bc3-8bfe-c4caba2b90d2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000751 — Austin Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; L-footprint simplified to nave+tower+vestibule+rear wing. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1866 one-story nave-form American-bond brick church, SW-facing, standing-seam metal front-gable roof, two-stage corner tower at front south corner (brick stage, frame belfry paired round-arched louvered openings, bracketed cornice, slender pyramidal spire + arrow vane), centered brick vestibule double-leaf doors+4-light transom, wood stoop, four-bay sides large 6/6 windows louvered shutters, small rear shed wing, brick ridge/gable flues, granite foundation. Parsonage behind NOT modelled. Photos 1-3 viewed.

## Match decision

Chosen GERS `891e153b-2baa-415c-a3bb-42e693eeea77` v1, score 115.0, dist 0.0 m,
area 293.7 m², sources OpenStreetMap. score 115 name-sim 1.00 point-in-footprint; L-outline 293.7m2 includes tower/vestibule/rear wing, nave modelled 12.5x21m on its axes.
Anchor = footprint ring vertex-mean (-117.06927606666666, 39.491928566666665), never the NRHP point
(-117.06918599399995, 39.49201684600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.5×21.0 m block on footprint axes
   (u at 140.0°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.2 m / total 13.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix round (re-judge pending; front-matter quality unchanged): nave narrowed 12.5->11.0 m and total lengthened to 22.4 m rooted in the L outline (nave u -5.1..5.9, v -10.8..6.0; vestibule in front L strip to v=8.6; rear shed inside to v=-13.8), spire slimmed/steepened (half-width 1.95->1.35 m on narrower belfry) with bracketed cornice, pale louvered shutter panels flanking regular four-bay side windows (dark glass), bricked front panel as wall material not an arched window, granite foundation band. Regression vs stage 3: side bays remain evenly spaced/rectangular, no unevidenced complexity; silhouette is a plain slender pyramidal spire + vane post as in Photo 1.

## Judge reviews

# Judge review — 03000751 Austin Methodist Church

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Nave is too wide/short in proportion (12.5x21 m) with vestibule and rear wing protruding beyond the L footprint, and the corner-tower spire reads squat/wide against the slender pyramidal spire in Photo 1.
footprintProblem: wrong-shape

## Assessment
Four-bay sides, paired round-arched belfry openings, centered vestibule, rear shed wing, stoop and vane post are present; louvered shutters are only implied by pale window panels and the front bricked panel is an arched window.

## Regression / detail checks
Window regularity: side bays evenly spaced and rectangular; no regression shapes. Silhouette: spire is a plain pyramid (no arrow-vane detail beyond post) and too broad at base; bracketed belfry cornice is only a band.

## Fix instructions
Narrow/lengthen nave within the L outline, pull vestibule/rear wing inside footprint, slim and steepen spire, add shutter panels and bracketed cornice.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared multi-view candidate render vs stage-3, nomination Section 7 and photo sheet (cache-tranche1-2), and sculpt palette/dimensions. Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Vestibule/stoop sit left of the front-gable centre and project past the L outline, eave brackets are added where the nomination documents brackets only at tower/vestibule, and the arrow vane is only a post; nave/tower otherwise now read in Photo 1 proportion.
footprintProblem: wrong-shape

Assessment: Narrowed/lengthened nave, slim steep pyramidal spire on narrower belfry with paired round-arched louvered openings and bracketed cornice, regular four-bay sides with dark glass and pale louvered shutter panels, bricked front panel as wall, granite foundation band, rear shed wing and ridge/gable flues all match Section 7/Photos 1-3. Brick walls, light standing-seam metal roof and pale trim are correct.
Regression/detail check vs stage-3: side bays remain evenly spaced and rectangular (shutters added symmetrically, no irregular/overlapping openings); spire silhouette improved from squat/wide to plain slender pyramid + vane post, no statue/finial confusion; no complexity added without evidence except eave brackets noted above.
