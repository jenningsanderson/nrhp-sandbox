---
nrhp_ref: 98001086
name: King--McBride Mansion
state: nevada
county: storey
city: Virginia City
address: 26-28 S. Howard St.
gers_id: 465e6ff8-99f8-4c3d-8110-0004b4e8348a
overture_version: 3
status: finished
held_reason: null
lon: -119.651880225
lat: 39.31037925
eave_height_m: 8.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001086
sculpt: sculpt.py
anchor:
  lon: -119.651880225
  lat: 39.31037925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fcf95ba7b6e95dc0c4a34396bba743409b5b7c65b9e95dc099f04bfdbca743407dfa1928bae95dc0a177746db9a74340a8f8646ab7e95dc0cc2a6c06b8a74340fcf95ba7b6e95dc0c4a34396bba74340
  bbox:
  - -119.6519871
  - 39.3103035
  - -119.6517733
  - 39.310455
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: 0bac3fe3-caab-4311-83b3-87f77c82dec6
  rejudge_agent: da7eafb2-b058-4bc3-8bfe-c4caba2b90d2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001086 — King--McBride Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; narrow margin flagged. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

ca1876 three-story double-bay wood-frame Italianate mansion irregular plan, clapboard, hipped cedar-shake roof four gabled dormers (1970s, 2 east 1 each N/S) flat skylight iron widow's-walk railing flat hips, boxed cornice frieze brackets, four brick chimneys 2 each N/S, white gold/black trim, tall narrow 1/1 sash bracketed hoods, wide belt course between floors, central portico between bays four Doric/Corinthian columns entablature dentils pilasters knee balustrade balcony roof, entry etched glass Tiffany transom. Garage/addition not modelled. Photo 1 east facade viewed.

## Match decision

Chosen GERS `465e6ff8-99f8-4c3d-8110-0004b4e8348a` v3, score 39.8, dist 0.2 m,
area 193.3 m², sources OpenStreetMap. score39.8 dist0.2m margin5.8 over 74.9m2 neighbour; 12.7x15.2m fits mansion, neighbour likely garage/addition.
Anchor = footprint ring vertex-mean (-119.651880225, 39.31037925), never the NRHP point
(-119.65189508899999, 39.31044493200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.7×15.2 m block on footprint axes
   (u at -108.2°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 8.6 m / total 11.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix round (re-judge pending; front-matter quality unchanged): angled double-bay projections (trapezoid prisms with front + angled-face windows) added flanking the central portico inside the footprint front line, window rhythm rebuilt to three rows on bays/sides/rear with two belt courses, widow's-walk railing around the flat skylight deck, portico entablature with dentils/pilasters/balcony balustrade, glass made dark with gold reserved to trim hoods/bands. Regression vs stage 3: windows remain regular tall sash in aligned rows/bays (no irregular overlapping shapes), dormers/chimneys/hip silhouette retained.

## Judge reviews

# Judge review — 98001086 King--McBride Mansion

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Irregular double-bay plan is a plain rectangle: the angled bay projections flanking the central portico and the three-story window rhythm are missing (only two window rows), so the east facade in Photo 1 is not reproduced.
footprintProblem: none

## Assessment
Hipped roof with flat skylight deck, four dormers, four chimneys, belt course, bracket band and four-column portico with balcony rail are present; gold window accent reads as gold glass rather than white/gold/black trim with dark sash.

## Regression / detail checks
Window regularity: windows regular but too few rows/bays for a three-story double-bay mansion. Silhouette: dormers/chimneys present; widow's-walk railing missing, portico entablature/dentils simplified to a slab.

## Fix instructions
Add angled double bays and third-story openings, widow's-walk railing, portico entablature/pilasters; make glass dark, reserve gold for trim.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared multi-view candidate render vs stage-3, nomination Section 7 and photo sheet (cache-tranche1-2), and sculpt palette/dimensions. Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Documented white with gold/black trim renders as white clapboard with uniform cream trim (gold reserved to hoods/bands in intent, not in material), and side/rear three-by-three window rhythm is inferred-regular where only the east facade is photographed.
footprintProblem: none

Assessment: Three-story double-bay Italianate massing with angled bay projections (front + angled-face windows) flanking the central portico, three window rows on bays/sides/rear, two belt courses, hipped cedar-shake roof with four gabled dormers (two front, one each side), flat skylight deck with widow's-walk railing, four brick chimneys, boxed/bracketed cornice, and portico entablature with dentils, pilasters, four columns and balcony/knee balustrades match Section 7/Photo 1. Glass is now dark; bays/portico stay inside the 12.7x15.2 m footprint front line.
Regression/detail check vs stage-3: windows remain regular tall sash in aligned rows/bays with no irregular overlapping shapes, gold glass removed, dormer/chimney/hip silhouette retained; added bays, third row and railing are documented features, not unevidenced complexity.
