---
nrhp_ref: 78002662
name: Wood, George H., House
state: utah
county: iron
city: Cedar City
address: 432 North Main St.
gers_id: 94635740-c86a-4435-b257-150ec53d5da5
overture_version: 1
status: held
lon: -113.06151269
lat: 37.68495181
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002662
anchor:
  lon: -113.06151269
  lat: 37.68495181
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005471e316f3435cc066005e55acd74240b995140ef3435cc0ecc84741a6d74240f83b6fbeec435cc034bdc458a6d7424093173ec7ec435cc01935046cacd74240a4062eeaee435cc0dd787764acd74240f70489edee435cc0835550acaed7424080a378f0ee435cc02e0906c6b0d7424038eede9bf0435cc01dcc26c0b0d74240af4fef98f0435cc000d358b1aed742405b519495f0435cc0cc3b985eacd742405471e316f3435cc066005e55acd74240
  bbox:
  - -113.061712
  - 37.6847612
  - -113.0613247
  - 37.6850822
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

# 78002662 — Wood, George H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

George H. Wood House 1889, 432 N Main, Cedar City: 2-story light salmon-orange brick, regular saltbox roof, half-finished (intended mirror double; filled masonry door openings north wall, front west doors far north), 4 rooms 2 per floor double-depth, 4 bays each elevation, segmental-arch first-floor/flat-arch second bays, 2/2 sash (lower front/rear 6/4 picture windows), wood sills/lintels, transom door bays, 2 brick chimneys south wall, moulded cornice slight returns N/S, metal tie-bars at 2nd floor, small 1-story gabled NE addition same brick; milkhouse/summerhouse east separate. Text Section 7 + Photos pp.1-4 viewed.

## Match decision

Top candidate 94635740 (3.8 m, score 36.2, 828 m2) is merged lot/complex outline: south 34x20 m rectangle + north 9x14.8 m protrusion. House modelled on north protrusion (front west to Main, south-wall chimneys); south rectangle/milkhouse not modelled. Identity held (merged footprint).
Anchor = footprint ring vertex-mean (-113.06151269, 37.68495181),
never the NRHP point [-113.06160015399996, 37.684981754000034]. Footprint 828.4 m2, dist 3.8 m,
score 36.2, sources ['OpenStreetMap'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.6 m. Eave 6.4/saltbox ridge 9.6 m from photos (2 story, tall proportion); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Regularised 4 bays x 2 floors on all elevations (segmental-arch first floor, flat-arch second, 6/4 picture windows lower front/rear), metal tie-bars, cornice returns, transom door surround, filled north door outlines, NE gabled addition sash; salmon-orange brick walls/chimneys with dark glass; panelised walls. House remains modelled on north protrusion only, south rectangle/milkhouse excluded, merged-footprint identity held.

## Judge reviews

# Judge review — 78002662 Wood, George H., House (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: 4-bay rhythm on each elevation/floor does not read and the house is modelled only on the north protrusion of an 828 m2 merged lot outline; tie-bars, cornice returns and transom door bays absent.
footprintProblem: merged

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Confirm north protrusion is the house and exclude south rectangle/milkhouse from the shipped footprint/anchor.
2. Regularise 4 bays x 2 floors: segmental-arch first floor, flat-arch second, 2/2 sash, 6/4 picture windows lower front/rear.
3. Add south-wall chimneys (present), metal tie-bars, filled north door openings, small NE gabled addition in matching salmon-orange brick.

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
Largest discrepancy: House modelled only on north protrusion of 828 m2 merged lot outline; 4-bay rhythm improved but south rectangle/milkhouse exclusion leaves footprint/anchor held.
footprintProblem: merged
Regression check: No regression vs stage-3: segmental/flat-arch bays regularised, tie-bars/transom/filled doors added, chimneys salmon brick.
