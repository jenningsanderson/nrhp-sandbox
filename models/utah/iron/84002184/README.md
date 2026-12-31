---
nrhp_ref: 84002184
name: Cedar City Railroad Depot
state: utah
county: iron
city: Cedar City
address: 220 N. Main St.
gers_id: c1c9db35-45d3-4132-9a65-bf17f8de45b7
overture_version: 2
status: held
lon: -113.06233668333333
lat: 37.6818557
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002184.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002184.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002184
anchor:
  lon: -113.06233668333333
  lat: 37.6818557
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003dc8fcedfc435cc0031775f74ad74240294effa300445cc00398327040d7424018bb33c9fe435cc01651137d3ed742407a765490fa435cc057d350fe49d7424055528259fc435cc0fdf7e0b54bd74240aec8f9acfc435cc0987a27b04ad742403dc8fcedfc435cc0031775f74ad74240
  bbox:
  - -113.0625391
  - 37.6815945
  - -113.0621682
  - 37.681998
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 84002184 — Cedar City Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Cedar City Railroad Depot 1923, 220/241 N Main: long rectangular 1-story brick, gable roof, stone foundation, 13 bays wide x 3 deep, identical E/W facades, 2-bay gable pavilion projecting each side slightly off-center (5 bays south, 6 north), 2 round-arch pavilion windows, arched doors with large transoms, large rectangular windows divided transom + paired double-hung, large L-shaped covered waiting/bus shelter south end (2 arched bays S/E, low hip roof, massive brick piers, square columns, wood arches), small north porch same elements. Text Section 7 + Photos pp.1-4 viewed. Extant (Depot Grill, closed 2020).

## Match decision

REASSIGNED: top candidates are named neighbours (Cedar City Library in the Park 163 m, Best Western 32 m merged). Chosen c1c9db35 (46.7 m, 545 m2, 45 m long diagonal strip) by size/shape convergence: 13-bay depot + pavilion + south waiting shelter along rail alignment. Identity held.
Anchor = footprint ring vertex-mean (-113.06233668333333, 37.6818557),
never the NRHP point [-113.06206709399999, 37.68136876900007]. Footprint 544.8 m2, dist 46.7 m,
score 0.0, sources ['OpenStreetMap'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.4 m. Eave 4.6/ridge 7.4 m from photos (1 story, tall windows, gable pavilion); no Overture height for chosen candidate.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Identical 13-bay long facades with paired sash/transom bands and brick pilasters, off-centre 2-bay gable pavilion with round-arch windows/doors and gable discs, south L-shaped waiting/bus shelter with massive piers, square columns, wood arches and entablature, small north porch likewise; dark glass, stone foundation trim; panelised walls. Reassigned-footprint identity remains held pending address/rail-alignment verification, GERS unchanged.

## Judge reviews

# Judge review — 84002184 Cedar City Railroad Depot (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 1/5
- Features: 1/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 2/1/1/3/2 = 1.80
Verdict: HELD
Largest discrepancy: 13-bay depot identity absent: projecting 2-bay gable pavilion with round-arch windows, arched transom doors, paired sash and L-shaped waiting shelter on massive brick piers do not read; reassigned footprint 46.7 m from NRHP point.
footprintProblem: unsure-match

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Verify the 45 m diagonal strip is the depot (named neighbours were rejected) at address/rail-alignment level.
2. Build identical E/W 13x3-bay facades, off-centre pavilion (5 bays south/6 north), round-arch pavilion windows.
3. Add south waiting/bus shelter (low hip, brick piers, square columns, wood arches) and small north porch.

## Re-judge — stage 5 (independent, 2026-12-30)

Independent re-judge (did not sculpt/fix/judge this model originally).
Rendered `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
and `rounds/stage-3.gltf` with `pipeline/render_gltf_png.py`; compared
against cache-ut2 nomination Photos/Section 7 evidence, README
(incl. Stage 5 notes) and prior JUDGE.md above. Wall texture/colour
judged from embedded texture + sculpt palette (PNG renderer does not
draw wall texture and triangulates panels); massing/openings/features
from render. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Reassigned 45 m diagonal footprint 46.7 m from NRHP point unverified; 13-bay rhythm now regular but pavilion round-arch windows and waiting-shelter piers/arches token.
footprintProblem: unsure-match
Regression check: No regression vs stage-3: paired sash/transom bands and shelter/porch added, openings regular; identity unchanged.
