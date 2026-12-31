---
nrhp_ref: '84001090'
name: I.O.O.F. Building
state: idaho
county: bonneville
city: Idaho Falls
address: 393 N. Park Ave.
gers_id: c26d54ea-a819-4576-8eb9-20a6bf183836
overture_version: 1
status: finished
held_reason: null
lon: -112.041107
lat: 43.4926157
eave_height_m: 8.4
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001090
sculpt: sculpt.py
anchor:
  lon: -112.041107
  lat: 43.4926157
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000f0cf566f9e025cc0cfa67e390ebf45400b75fd27a4025cc044dfddca12bf454076c6f7c5a5025cc0755b7dd00ebf4540cc4f60f09f025cc0d1706f230abf4540eab0c22d9f025cc09b6be22e0cbf4540f0cf566f9e025cc0cfa67e390ebf4540
  bbox:
  - -112.041368
  - 43.4924969
  - -112.0409201
  - 43.492761
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 84001090 — I.O.O.F. Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1909 Romanesque Revival brick painted light cream, mustard raised trim, east facade three bays over altered storefront, central paired sash under raised round arch, flanking Chicago windows, triangle pediment moldings, stepped corbel cornice, four sheet-iron capped towers, central outset bay with IOOF legend/stained panel (plain), north facade ten second-story sash. Photo from east.

## Match decision

NRHP point erroneous (~42km north, no candidates); reassigned by exact-name I.O.O.F Building footprint c26d54ea 32.8x15.8m at 393 N Park Ave, appearing as candidate for neighbouring Hasbrouck. Duplicate GERS: none, not claimed by another ref. Rejected NRHP point.
Candidate score 31.1, dist 23.6m, area 507.6m2, evidence ['dist 23.6m', "name-sim 0.59 'I.O.O.F Building'"].
Anchor = footprint ring vertex-mean (-112.0411070, 43.4926157), never the NRHP point [-112.04772478299998, 43.87440460100004].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 32.8x15.8 m on footprint axes (u at 151deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 8.4 m / total 10.1 m from nomination stories/dimensions and photo proportion.
Wall [0.68, 0.58, 0.42, 1], roof [0.3, 0.27, 0.24, 1], accent [0.7, 0.52, 0.2, 1], texture brick — documented material colours, wall baseColorFactor readable.
Gaps: Towers as capped piers, not spires; legend/stained glass plain panel. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 84001090 I.O.O.F. Building

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Four sheet-iron capped towers are token piers and the raised triangle pediment moldings over the east bays are absent; central legend/stained panel is plain.
footprintProblem: none

Exact-name reassigned footprint (NRHP point erroneous) at 393 N. Park Ave. with lot depth matching the nomination; cream-painted brick with mustard trim, three-bay east front with central round arch and Chicago windows, ten north second-story sash and corbel cornice band match the east photo.
