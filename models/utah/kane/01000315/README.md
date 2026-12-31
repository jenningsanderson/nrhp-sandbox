---
nrhp_ref: 262349
name: Johnson, William Derby, Jr., House
state: utah
county: kane
city: Kanab
address: 54 S. Main St.
gers_id: 1efe5e75-b9cf-430c-90f0-5310e6a2106f
overture_version: 2
status: held
lon: -112.52887495
lat: 37.047113216666666
eave_height_m: 4.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000315
anchor:
  lon: -112.52887495
  lat: 37.047113216666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bb3c4272d7215cc068cc24ea05864240f1dcd671d7215cc096e2f43f0a86424037aeda90da215cc0e9e04f430a86424037aeda90da215cc073a2b83e078642407fd6a13fd9215cc073a2b83e0786424014967840d9215cc0fd8bfbea05864240bb3c4272d7215cc068cc24ea05864240
  bbox:
  - -112.5289652
  - 37.0470555
  - -112.5287747
  - 37.0471882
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

# 01000315 — Johnson, William Derby, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Johnson House 1884-85, 54 S Main, Kanab: 1.5-story frame cross-wing connected to 2-story frame Italianate box, balloon frame drop siding, rock-faced sandstone foundation, intersecting gables + pyramidal roof portion in wood shingles, east/north/southwest porches, west porch-balcony and east balcony rebuilt, corbelled brick chimneys, double-hung windows with flat hoods, cream/mustard/maroon colors, French doors south. Text Section 7 + floor/site plans + Photos pp.1-16 viewed.

## Match decision

DUPLICATE POINT: Johnson and Rider-Pugh share identical NRHP point and candidate list; same GERS cannot serve both. Johnson assigned nearest/larger L-shaped candidate 1efe5e75 (25.4 m, score 14.6, 216 m2) whose notch/cross-wing+box massing matches floor plan; Rider assigned next candidate by size (see 01000316). Identity held pending address-level verification.
Anchor = footprint ring vertex-mean (-112.52887495, 37.047113216666666),
never the NRHP point [-112.52898705499996, 37.04685012600004]. Footprint 215.8 m2, dist 25.4 m,
score 14.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 8.4 m. Cross-wing eave 4.2/ridge 6.4, Italianate box eave 6.4/pyramidal top 8.4 m from photos (1.5 + 2 story); Overture height 3.4 m rejected as ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Attached east/north porches with decks/entablatures/rails, added southwest porch and west porch-balcony with deck and balustrade, flat window hoods, regular west/south sash and north door; cream/mustard/maroon scheme kept with darkened glass so red infill no longer dominates; panelised walls. Identity remains HELD: duplicate NRHP point with Rider-Pugh not resolved by sculpting, address-level verification at 54 S Main still owed, GERS unchanged.

## Judge reviews

# Judge review — 01000315 Johnson, William Derby, Jr., House (kane County, Utah)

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
Largest discrepancy: Detached/floating balcony and window panels beside the house, and identity is unresolved: Johnson and Rider--Pugh share the identical NRHP point/candidate list.
footprintProblem: unsure-match

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Verify identity at address level (54 S Main) before further sculpting; do not share/reassign GERS on size alone.
2. Remove floating panels; attach east/north/southwest porches, west porch-balcony and east balcony to the walls.
3. Restore flat-hooded double-hung rhythm and cream/mustard/maroon scheme; red opening infill currently dominates.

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
Largest discrepancy: Identity unresolved: duplicate NRHP point/candidate list with Rider--Pugh, address-level verification at 54 S Main still owed; pyramidal roof dominates the cross-wing.
footprintProblem: unsure-match
Regression check: No regression vs stage-3: floating panels removed, porches/balcony attached, flat hoods and regular sash added.
