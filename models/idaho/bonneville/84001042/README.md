---
nrhp_ref: '84001042'
name: Hotel Idaho
state: idaho
county: bonneville
city: Idaho Falls
address: 482 W. C St.
gers_id: 03e85e6f-6c65-4e41-89c4-6913d55fdc87
overture_version: 2
status: finished
held_reason: null
lon: -112.04013
lat: 43.495038
eave_height_m: 11.2
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001042
sculpt: sculpt.py
anchor:
  lon: -112.04013
  lat: 43.495038
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000999020a68e025cc0edd22b0a60bf4540093df60e92025cc0333102cf62bf454060d50fa095025cc026bc4e3459bf4540cdd9f11593025cc068f9cb3857bf454004cb113290025cc09a643fe65ebf4540935a83528f025cc0e877503f5ebf4540999020a68e025cc0edd22b0a60bf4540
  bbox:
  - -112.0403824
  - 43.4948493
  - -112.0399566
  - 43.4952029
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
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

# 84001042 — Hotel Idaho

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage-4 was the judge gate on stage-3 geometry).
Status held: independent judge final stage-5 3.40 HELD (stage-3 3/3/2/4/4 = 3.20 HELD), footprintProblem: none; stage-6 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1917 three-story brick Renaissance Revival hotel, stepped parapet rusticated coping, pedimented section over two front bays + first side bay, diamond/rectangular concrete panels (plain, no lettering), denticulated cornice, raised brick pilasters, Chicago windows upper, rusticated sills, side three bays, segmental-arch east windows. Photo from south.

## Match decision

Point-in-footprint score90, L footprint 36.9x19.3m modelled as front block + rear wing following outline notch. Rejected Bank of Idaho/Museum name-similar.
Candidate score 90.0, dist 0.0m, area 559.0m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.0401300, 43.4950380), never the NRHP point [-112.04015360399995, 43.49495753800005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 36.9x19.3 m on footprint axes (u at 61deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 11.2 m / total 12.2 m from nomination stories/dimensions and photo proportion.
Wall [0.52, 0.3, 0.22, 1], roof [0.27, 0.25, 0.23, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick — documented material colours, plain write_model, wall texture coloured from WALL (no beige stage texture).
Gaps: Panels plain; storefront altered simplified. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge largest discrepancy)

Stepped parapet with trim coping and pedimented front/first-side-bay sections, raised brick pilasters front+side with capitals, plain rectangular panels and stepped diamond panel, denticulated cornice with brackets, Chicago-window side lights, chimney lowered below parapet.

## Stage-6 fix (judge final largest discrepancy)

Parapet raised (coping 12.25 m) with stepped pedimented front/first-side-bay sections to 13.25 m; pilasters widened/deepened (1.36 m wide, 0.52-0.62 m proud) with trim capitals and bases front+long side; concrete rectangle/diamond panels enlarged on pediment face; ground-floor arched openings added along long (north) side aligned with upper bays; chimney restored tall (1.3 m square brick to 13.9 m, above parapet per photo). footprintProblem: none.

## Judge reviews

# Independent judge — 84001042 Hotel Idaho

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Renaissance Revival identity is largely absent: stepped/pedimented parapet is two token boxes, and raised pilasters, diamond/rectangular concrete panels and denticulated cornice are missing; chimney rises well above the parapet.
footprintProblem: none

Three-story L-plan brick block following the point-in footprint, two wide Chicago-window front bays, five arched side bays over two floors and segmental-arch south windows give the right massing and openings, but features score below the bar.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Stepped/pedimented parapet, pilasters and diamond panel are present but low/token against the photo, long side lacks ground-floor openings, and the chimney was lowered to an invisible roof nub.
footprintProblem: none

Final scores: 3/3/4/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Raised parapet/pediment, proud pilasters, side ground-floor openings and restored chimney fix stage-5, but the diamond/rectangular pediment panels remain token/invisible and the chimney is a stubby block versus the photo's tall stack.
footprintProblem: none
