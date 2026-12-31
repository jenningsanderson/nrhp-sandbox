---
nrhp_ref: 84002186
name: Old Main and Science Buildings
state: utah
county: iron
city: Cedar City
address: Southern Utah State College campus
gers_id: 43ee6334-cbe6-415a-9338-dcc794d107ad
overture_version: 2
status: held
lon: -113.06853618571428
lat: 37.67615537857143
eave_height_m: 11.0
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002186
anchor:
  lon: -113.06853618571428
  lat: 37.67615537857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000006da23b2d64445cc02e64647f8fd64240d869ff5e65445cc004e5b67d8fd642408b70935165445cc00c5872158bd642400ef38a4c65445cc08025fcf785d64240e6b0fb8e61445cc09e9acb0d86d64240b62c5f9761445cc08432e8df89d64240ec70cf4e61445cc019f2bee089d6424057b1f84d61445cc0faec80eb8ad642404b90115061445cc0dcb930d28bd642408dadb19561445cc0eef60fd88bd64240e6c704a161445cc0bd1e4c8a8fd64240f19d98f562445cc0fedfc7878fd64240e57cb1f762445cc0c2db831090d64240a342d02c64445cc0c2db831090d642406da23b2d64445cc02e64647f8fd64240
  bbox:
  - -113.0686872
  - 37.6759634
  - -113.068439
  - 37.6762715
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
---

# 84002186 — Old Main and Science Buildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Old Main (1898) and Old Science Building (1904), Southern Utah campus: both 3-story Second Renaissance Revival, stone first floor, brick upper 2, belt courses at sill levels, projecting modillion cornice, low-pitch hip roof, arched entrance with fanlight/double doors/sidelights, long narrow double-hung windows. Old Main 13x8 bays, central 3-bay 3-story pavilion (2 stone/1 brick) low hip, octagonal bell tower tent roof, date stone, west 2-story porch addition. Science 12x7 bays, asymmetrical facade, 2-bay? 3-bay 2-story pavilion flat roof balustrade, arched 2nd-floor windows, small cupola, ivy. Text Section 7 + Photos pp.1-6 viewed.

## Match decision

Two named buildings: Old Main candidate 43ee6334 named 'Old Main' (666 m2, 33.9 m) anchor; Science candidate de67e886 named 'R.C. Braithwaite Liberal Arts Center' (658 m2, 8.6 m from NRHP point, c.52 m south) included as second FOOTPRINTS entry and modelled offset south. Name convergence for both.
Anchor = footprint ring vertex-mean (-113.06853618571428, 37.67615537857143),
never the NRHP point [-113.06837214799998, 37.675670868000054]. Footprint 666.2 m2, dist 33.9 m,
score 6.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Old Main'.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 11.0 m, total 17.0 m. Eave 11.0/low hip ridge 13.2, Old Main bell tower 17.0, Science cupola 15.2 m from photos (3 story); Overture heights 9.0/9.8 m low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Raised/enlarged Old Main octagonal bell tower (tent roof, arch openings) and Science cupola, 3-bay pavilions on both buildings with regular sash, arched entrances with fanlight discs/sidelights, stone first floor with rustication bands vs brick upper floors, belt courses and modillion brackets on three sides, date-stone panel; dark glass, panelised walls.

## Judge reviews

# Judge review — 84002186 Old Main and Science Buildings (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 1/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/3/1/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Two hip-roof blocks with window rows, but identity features are missing/tiny: central pavilions, octagonal bell tower, Science cupola, arched fanlight entrances, belt courses, modillion cornice and stone first floor do not read.
footprintProblem: none

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Raise Old Main octagonal bell tower (tent roof) and Science cupola to photo scale; add 3-bay pavilions (Old Main 3-story, Science 2-story flat/balustrade).
2. Differentiate stone first floor from brick upper floors with belt courses at sill levels and projecting modillion cornice.
3. Regularise 13x8 and 12x7 bay rhythms with long narrow sash and arched entrances; check inter-building spacing/orientation.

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

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Two hip-roof blocks with regular rows, but central pavilions, octagonal bell tower/Science cupola and arched fanlight entrances remain small vs Photos pp.1-6.
footprintProblem: none
Regression check: No regression vs stage-3: stone first floor/belt courses/modillions and pavilions added; towers still under-scaled, no window irregularity.
