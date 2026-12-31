---
nrhp_ref: 786539
name: Kanab (Union Pacific) Lodge
state: utah
county: kane
city: Kanab
address: 86 S 200 W
gers_id: 71042395-86b4-4523-80c9-a13f5064582a
overture_version: 1
status: held
lon: -112.53336791764707
lat: 37.04669574705882
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000153
anchor:
  lon: -112.53336791764707
  lat: 37.04669574705882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001200000093ab58fc26225cc088a647aef6854240d46cd4f926225cc0b2a1f6b6f4854240ea5102ac1f225cc0fa9573cef48542403d505daf1f225cc0227f7a7df7854240eb9c55551e225cc00a3dac81f7854240327ac95a1e225cc0d24554f2fb8542405bb1bfec1e225cc0a9c6a6f0fb854240d82ec8f11e225cc04750a15f00864240be22090c23225cc08f160c53008642403684190923225cc084a2d4b9fd85424007d8a26021225cc00120ddbefd854240967b815921225cc069cf1bddf7854240ff6a1f3c24225cc09953b8d4f78542407ce8274124225cc0b5fe9600fc854240ab07cc4326225cc0a3c1b7fafb85424022ab5b3d27225cc0d3799e89fa854240a42d533827225cc0f3e670adf685424093ab58fc26225cc088a647aef6854240
  bbox:
  - -112.533645
  - 37.0465306
  - -112.5331014
  - 37.0468864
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

# 03000153 — Kanab (Union Pacific) Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Kanab (Union Pacific) Lodge, 86 S 200 W: complex 1880s-1930s. North c.1885 1.5-story brick central-passage house facing east, sandstone foundation, 3 small front dormers + larger north dormer, 1/1 windows flanking central door, corbelled chimneys, Tuscan porch columns, balcony removed/porch roof altered. South lobby/dining/kitchen 1928-32 frame square-butt shingle, sandstone foundation/fireplaces/chimneys, dining room c.74x44ft projecting east with central 2-story space, band windows 2/2, small round windows with keystones E/W, cornice returns. SW 1938 frame laundry with monitor skylight. Text Section 7 + Photos pp.1-12 viewed.

## Match decision

Point-in-footprint top candidate 71042395 (score 90, 1142 m2, 48.3x39.3 m) merged complex outline; modelled as subdivided house/lobby/dining/laundry volumes inside footprint. Identity held (merged complex).
Anchor = footprint ring vertex-mean (-112.53336791764707, 37.04669574705882),
never the NRHP point [-112.53325532099996, 37.04661476200005]. Footprint 1141.9 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: shingle wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.8 m. House eave 5.0/ridge 8.2, dining central space top 8.8, additions eave 3.8-5.2 m from photos; Overture height 4.6 m is complex average.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Subdivided merged complex with junction pilasters and distinct eave bands for house/lobby/dining/laundry, house regular 1/1 sash + porch deck/entablature + corbelled chimney caps (3 front dormers retained), dining continuous band windows with trim strips and enlarged round keystone windows + cornice returns, lobby/laundry regular windows and seated monitor skylight; dark glass, sandstone trim; panelised walls. Merged-footprint identity remains held; non-contributing/altered parts not separately modelled beyond these volumes.

## Judge reviews

# Judge review — 03000153 Kanab (Union Pacific) Lodge (kane County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: Merged 1,142 m2 complex reads as undifferentiated sprawl: c.1885 brick house (3 front dormers, Tuscan porch) and 1928-32 lobby/dining (band windows, round keystone windows, 2-story dining space) are not legible as distinct buildings.
footprintProblem: merged

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Subdivide house/lobby/dining/laundry volumes with documented heights and materials (brick house vs square-butt shingle frame).
2. Add house dormers/porch columns/corbelled chimneys and dining band + round windows, cornice returns, monitor skylight on laundry.
3. Record which parts of the merged footprint are non-contributing/altered rather than filling the whole outline.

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
Largest discrepancy: Merged 1,142 m2 complex still reads as sprawl; c.1885 house vs 1928-32 lobby/dining subdivision legible only by bands/dormers, not distinct buildings.
footprintProblem: merged
Regression check: No regression vs stage-3: band/round windows and dormers added, openings regular; complexity added without resolving merged identity.
