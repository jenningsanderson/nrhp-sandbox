---
nrhp_ref: '83003451'
name: Celora Stoddard/Lon Harmon House
state: arizona
county: maricopa
city: Phoenix
address: 801 N. 1st Ave.
gers_id: 558b2928-876f-43ff-83eb-5685c7c4f096
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07473917
lat: 33.45690725
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003451.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003451.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003451
sculpt: sculpt.py
anchor:
  lon: -112.07473917
  lat: 33.45690725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000070ed4449c8045cc0d25625917dba4040213020c5ca045cc08a90ba9d7dba4040fdcc6acbca045cc0b08cb2237aba404040aec387c8045cc08c12f4177aba4040764e5887c8045cc0aae3e7757aba4040ac1f9be4c7045cc056e58c727aba4040e1bf2fe4c7045cc01b8524b37aba40405f6ee646c7045cc0c786c9af7aba404082d19b40c7045cc025dfb6007eba4040db2d6e48c8045cc0a25cbf057eba404070ed4449c8045cc0d25625917dba4040
  bbox:
  - -112.0748776
  - 33.456851
  - -112.0746614
  - 33.4569709
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003451 — Celora Stoddard/Lon Harmon House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

Inventory form in Photos PDF Section 7 + inset photo viewed (Text not digitized). Two-story stucco Mission Revival, main mass surrounded by arcaded porch, hipped Spanish tile roof, porch arcade curvilinear parapet with dark projecting band, arched openings over solid railing with sill, centre entrance larger arch + parapet feature, curvilinear parapeted dormer with louvered ventilator on street slope, double-hung windows single/grouped.

## Match decision

Chosen GERS `558b2928-876f-43ff-83eb-5685c7c4f096` v1, score 33.1, dist 6.9 m,
area 230.9 m², sources OpenStreetMap, USGS Lidar.
REASSIGNED: nearest narrow 5.7m strip h3.3 rejected as porch/ancillary; chosen 231m2 h8.6 two-story mass west, score33.1 dist6.9, size/height convergence. identity_held.
Anchor = footprint ring vertex-mean (-112.07473917, 33.45690725), never the NRHP point
(-112.07461837099999, 33.45681911600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -13.3..7.6,
   v -6.6..7.4 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: porch rebuilt as OPEN arcade — solid railing, piers, spandrel and stepped arch corbels, no solid walls/applied dark arches; inner porch-wall door/windows visible through arcade; curvilinear parapet as sine-profile segments on east+south with raised centre entrance feature; dark band in roof material (accent = glass only). Identity cap unchanged.

Palette WALL [0.88, 0.82, 0.7, 1] / ROOF [0.58, 0.3, 0.2, 1] / ACCENT dark glass [0.18, 0.2, 0.22, 1], TEXTURE stucco,
from documented materials above. Heights eave 6.6 m / total 9.2 m:
Eave 6.6/total 9.2m two-story + hipped tile roof; Overture h8.6 corroborates. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003451 Celora Stoddard/Lon Harmon House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: arcaded porch is solid walls with applied dark arches and stepped blocks, not a curvilinear-parapet arcade over a solid railing; identity reassigned
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Two-story stucco mass, hipped Spanish tile roof, east+south porch, larger centre entrance arch, dark parapet band, entrance parapet feature and parapeted street dormer all read. Opposite elevation is plain but regular. Nearest narrow strip was rejected for the 231 m2 two-story mass (score 33.1, 6.9 m); reassignment caps footprint at 2.5.

## Regression / detail check
Regression/detail: arch/window rhythm regular, dormer and chimney seated; curvilinear parapet detail is stepped approximation, no spurious spire/signage.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity reassignment caps footprint fit; curvilinear porch parapet still reads stepped/flat in render
footprintProblem: none
Critique: Open arcade rebuilt: solid railing, piers, spandrel and stepped arch corbels with inner door/windows visible through it, raised centre entrance feature and dark band in roof material; two-story stucco mass, hipped Spanish tile roof and parapeted dormer retained. Reassignment (231 m2, score 33.1) caps footprint at 2.5.
Regression/detail check: vs stage-3: solid porch walls/applied arches removed (tri count down), arch rhythm regular, no complexity without evidence; dormer/chimney seated.
