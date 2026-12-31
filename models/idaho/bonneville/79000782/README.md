---
nrhp_ref: '79000782'
name: U.S. Post Office
state: idaho
county: bonneville
city: Idaho Falls
address: 581 Park Ave.
gers_id: 23f1e777-c174-43b3-9641-9a3e8373dbc7
overture_version: 2
status: finished
held_reason: null
lon: -112.0400076
lat: 43.4942703
eave_height_m: 9.8
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000782
sculpt: sculpt.py
anchor:
  lon: -112.0400076
  lat: 43.4942703
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000bc010b0591025cc04ffbf72a43bf454098593ad590025cc0d24fdd0143bf4540c290306791025cc00236d6b441bf4540e778bb148d025cc04b7e7a223ebf45406b4606b98b025cc0d2b139bd41bf4540015130638a025cc0eea4cf5845bf4540abcdffab8e025cc0f92c74ca48bf45402e1f49498f025cc088bf812447bf45405798bed790025cc011e50b5a48bf4540fdbfeac891025cc0f46107df45bf45401b69047690025cc0e9e797d244bf45403f6df9ed90025cc0a283899a43bf4540f1738de090025cc0558a1d8d43bf4540bc010b0591025cc04ffbf72a43bf4540
  bbox:
  - -112.040148
  - 43.4940837
  - -112.0396965
  - 43.4944089
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 79000782 — U.S. Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1914-16 Federal Office Building/Post Office, 78x88ft, buff brick two storeys on stone foundation, five-bay Park Ave front, three central bays with 13ft arched openings between two-storey pilasters, stone entablature+balustrade, flat roof, four bays north/south sides. Photo front/south from Park Ave, entry detail.

## Match decision

Score38.4 dist1.6m margin over next 14.1; footprint main block 24.5x27.7m matches documented 78x88ft (23.8x26.8m); east wing strip in footprint modelled lower. Rejected named law-office blocks.
Candidate score 38.4, dist 1.6m, area 758.1m2, evidence ['dist 1.6m'].
Anchor = footprint ring vertex-mean (-112.0400076, 43.4942703), never the NRHP point [-112.03972079299996, 43.49424113900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 24.4x27.7 m on footprint axes (u at 151deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 9.8 m / total 10.7 m from nomination stories/dimensions and photo proportion.
Wall [0.62, 0.45, 0.3, 1], roof [0.28, 0.26, 0.24, 1], accent [0.8, 0.74, 0.62, 1], texture brick — documented material colours, wall baseColorFactor readable.
Gaps: Rear loading platform simplified; balustrade as band, no balusters. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 79000782 U.S. Post Office

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Buff brick renders too saturated orange-brown and the lower east wing is a blank box; the three central arched openings are not taller than the flanking arches and balustrade is only a band.
footprintProblem: none

24.4x27.7 m main block matches the documented 78x88 ft plan, five-bay arched front with upper sash and pilaster strips, four-bay arched sides, stone-coloured bands, entablature and entry steps all read against the Park Avenue photo.
