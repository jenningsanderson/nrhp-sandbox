---
nrhp_ref: 525276
name: Parry Lodge
state: utah
county: kane
city: Kanab
address: 89 E. Center St.
gers_id: a515700d-158d-4b5c-9a46-8af13ea482c8
overture_version: 2
status: held
lon: -112.52678959999999
lat: 37.04849503333333
eave_height_m: 3.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001734.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001734.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001734
anchor:
  lon: -112.52678959999999
  lat: 37.04849503333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0106000000020000000103000000010000000700000079bf1b1cb6215cc0738c1a023686424079bf1b1cb6215cc06dc9aa0837864240ee3c96e3ba215cc06dc9aa0837864240ee3c96e3ba215cc034f1b3363286424033eb7bc3b3215cc034f1b3363286424033eb7bc3b3215cc0738c1a023686424079bf1b1cb6215cc0738c1a023686424001030000000100000005000000b03a72a4b3215cc0c0266bd443864240fc5580efb6215cc01325c6d743864240ae731df4b6215cc0781508f13786424063580fa9b3215cc02517aded37864240b03a72a4b3215cc0c0266bd443864240
  bbox:
  - -112.5270318
  - 37.0484074
  - -112.5265969
  - 37.0485545
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 02001734 — Parry Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Parry Lodge, 89 E Center, Kanab: motel-restaurant complex, 8 contributing buildings. Modelled main building only: 1892 1.5-story frame house facing south, drop-novelty siding, simple gable roof ridge parallel to street, wood shingles, sandstone/concrete foundation, symmetrical facade, Gothic gable over front door, 2 dormers, full-width porch with square columns and balcony, multi-pane double-hung windows, Federal entrance surround, spindle gable ornament; flanked by 1-story east/west additions (1931 coffee shop west, dining east). Motel units/barn/bungalow/marquee NOT modelled. Text Section 7 + Photos pp.1-12 viewed.

## Match decision

Name-similar multipolygon a515700d 'Parry's Lodge' (9.6 m, score 53.4, 1301 m2 total): south polygon (main house+additions, 38.6x16.3 m) modelled; north polygon (later motel block) not modelled. Anchor = south-polygon ring vertex-mean. Identity held (complex/merged).
Anchor = footprint ring vertex-mean (-112.52678959999999, 37.04849503333333),
never the NRHP point [-112.52676758299998, 37.04832089200005]. Footprint 1301.3 m2, dist 9.6 m,
score 53.4, sources ['OpenStreetMap'],
name "Parry's Lodge".
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 7.2 m. Main house eave 4.6/ridge 7.2, 1-story additions eave 3.6 m from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Subdivided merged outline with pilasters and distinct bands (main house vs 1931 coffee-shop west / dining east additions, additions kept 1-story), symmetrical main south facade with paired shuttered sash, Federal surround and seated Gothic door gable, full-width porch deck/square columns/entablature with balcony deck and rails, dormer barge trim, regular addition/rear windows and sign plate; panelised walls. Motel units/barn/bungalow/marquee remain excluded; identity held (merged multipolygon).

## Judge reviews

# Judge review — 02001734 Parry Lodge (kane County, Utah)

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
Largest discrepancy: 1-story additions overwhelm the 1892 main house: its symmetrical south facade, Gothic door gable, 2 dormers, full-width porch/balcony and spindle ornament barely read inside the merged multipolygon.
footprintProblem: merged

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Subdivide the merged outline explicitly: main house vs 1931 coffee-shop west and dining east additions, with correct relative heights.
2. Raise/clarify main-house gable (ridge parallel to street), dormers, porch square columns + balcony, Federal surround.
3. Add regular multi-pane double-hung bays; keep motel units/barn/bungalow/marquee excluded and labelled.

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

Re-judge scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: 1892 main house still overwhelmed by 1-story additions in merged multipolygon; symmetrical south facade/Gothic door gable/dormers/balcony barely legible.
footprintProblem: merged
Regression check: No material regression vs stage-3, but added porch/balcony complexity does not improve main-house legibility; openings more regular.
