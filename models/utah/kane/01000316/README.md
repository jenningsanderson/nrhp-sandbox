---
nrhp_ref: 262350
name: Rider--Pugh House
state: utah
county: kane
city: Kanab
address: 17 W 100 S
gers_id: e6558962-49ee-4680-985b-de61351cd216
overture_version: 2
status: held
lon: -112.52887873333333
lat: 37.04736783333333
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000316
anchor:
  lon: -112.52887873333333
  lat: 37.04736783333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bbaf6fccd7215cc00a8be5f10f864240506f46cdd7215cc015ebafb211864240dd06b5dfda215cc015ebafb2118642404947dededa215cc0e19ba6cf0e864240917241c7d8215cc0b71cf9cd0e86424067f393c5d8215cc0e00b38f00f864240bbaf6fccd7215cc00a8be5f10f864240
  bbox:
  - -112.528984
  - 37.0473268
  - -112.5287963
  - 37.0474151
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

# 01000316 — Rider--Pugh House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Rider-Pugh House 1892-94, 17 W 100 S, Kanab: 1.5-story red brick central-block-with-projecting-bays, sandstone foundation/water table, asphalt shingle roof originally striped alternating painted shingles (now two colors), pedimented sandstone lintels, date 1894 central front bay, scrolled brackets/paterae, dark/light blue and maroon painted wood cornice/gable trim, north/east/west porches rebuilt/restored, 2 brick chimneys. Text Section 7 + site plan + Photos pp.1-8 and c.1899 photo viewed.

## Match decision

DUPLICATE POINT with Johnson (identical NRHP point/candidates): top GERS assigned to Johnson; Rider reassigned to next candidate e6558962 (52.7 m, 142 m2) by size convergence (c.3,000 sq ft over 3 floors implies c.140 m2 footprint vs Johnson larger cross-wing+box) and L/bay outline. Identity held pending address-level verification; duplicate-GERS avoided.
Anchor = footprint ring vertex-mean (-112.52887873333333, 37.04736783333333),
never the NRHP point [-112.52898705499996, 37.04685012600004]. Footprint 142.2 m2, dist 52.7 m,
score 0.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.4 m. Eave 4.6/ridge 7.4 m from photos (1.5 story, steep roof); Overture height 3.8 m rejected as ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Rebuilt projecting north front bay with gable, pedimented sandstone lintels and 1894 date panel, cross-gables over end bays to break the long low roof, north/east/west porches with decks/rails/entablatures, bracket rows and paterae, regular sash all elevations; chimneys now red brick (wall), blue kept only as dark trim/glass; panelised walls. Identity remains HELD pending address verification at 17 W 100 S (duplicate point with Johnson), GERS unchanged.

## Judge reviews

# Judge review — 01000316 Rider--Pugh House (kane County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 1/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 2/1/2/2/2 = 1.80
Verdict: HELD
Largest discrepancy: Central-block-with-projecting-bays form does not read: one long low roof, almost no openings/porches, and chimneys are painted the blue trim colour; match is 52.7 m away after duplicate-point reassignment.
footprintProblem: unsure-match

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Verify identity at 17 W 100 S first (duplicate NRHP point with Johnson).
2. Rebuild projecting front bay with 1894 date/pedimented sandstone lintels, north/east/west porches, scrolled brackets/paterae.
3. Chimneys must be red brick, not blue; restore two-colour/striped roof reading and regular sash.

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
Largest discrepancy: Identity unresolved (duplicate point with Johnson, 52.7 m reassignment); projecting bay/porches improved but central-block form still reads as one long house.
footprintProblem: unsure-match
Regression check: No regression vs stage-3: blue chimneys corrected to red brick, cross-gables and regular sash added, no floating geometry.
