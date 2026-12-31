---
nrhp_ref: 76001818
name: Parowan Meetinghouse
state: utah
county: iron
city: Parowan
address: Center block of Main St., between Center and 100 South St.
gers_id: 4e2405dc-7cc0-4ee0-a0e2-ae5a096dc430
overture_version: 3
status: held
lon: -112.828814775
lat: 37.84122845
eave_height_m: 6.2
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001818.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001818.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001818
anchor:
  lon: -112.828814775
  lat: 37.84122845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d6b1a5a20c355cc0ea888dc3aaeb4240cb2665f709355cc07f4864c4aaeb42409686d0f709355cc011aedbfbafeb4240d6b1a5a20c355cc07cee04fbafeb4240d6b1a5a20c355cc0ea888dc3aaeb4240
  bbox:
  - -112.8288962
  - 37.8411488
  - -112.8287333
  - 37.8413081
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
---

# 76001818 — Parowan Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Parowan Meetinghouse 1862-66, center block Main St: rectangular box 45x50 ft, 28 ft high, native red/orange-brown sandstone coursed rubble walls/foundation, low-pitched gable roof, louvered belfry with steep spire over entry, symmetrical front with two entrances (men/women), circular medallion upper front gable, simply moulded cornice/frieze, 16/16 double-hung windows 3 per side regularly spaced, 8/8 lower windows below, paneled entry doors c.2x8 ft, split-level interior. Text Section 7 + Photo p.1 (east side) viewed.

## Match decision

Point-in-footprint top candidate 4e2405dc named 'Parowan's Old Rock Church' (score 90, 252 m2, 14.3x17.6 m vs documented 13.7x15.2 m); name/size convergence.
Anchor = footprint ring vertex-mean (-112.828814775, 37.84122845),
never the NRHP point [-112.82878069299994, 37.84121846100004]. Footprint 251.9 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name "Parowan's Old Rock Church".
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 13.5 m. Documented height 28 ft (8.5 m) to ridge; eave 6.2/ridge 8.5, belfry/steeple total 13.5 m from photo. Overture height 2.2 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Walls inset to documented 45x50 ft (13.7x15.2 m) inside the larger Overture outline, 28 ft ridge retained; side elevations now 3x 16/16 over 8/8 with sash bars/lintels, twin paneled entrances with surrounds, enlarged circular medallion, moulded cornice/frieze and coursed-rubble bands/quoins; louvered belfry and steep spire enlarged to photo proportion; dark glass, panelised walls. Excess outline explained as footprint overhang, GERS/anchor unchanged.

## Judge reviews

# Judge review — 76001818 Parowan Meetinghouse (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 1/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/1/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: Side elevation is nearly blank: documented 3 regularly spaced 16/16 windows plus 8/8 lower row, twin entrances and circular medallion are missing, and belfry/spire is far too small; footprint 252 m2 exceeds documented 45x50 ft (208 m2).
footprintProblem: too-big

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Shrink/reconcile footprint to 45x50 ft and 28 ft ridge height; explain excess outline.
2. Add 3x 16/16 + lower 8/8 windows per side, two paneled entrances, medallion in front gable, moulded cornice/frieze.
3. Enlarge louvered belfry with steep spire over entry to photo proportion; coursed rubble red/orange sandstone.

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

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Walls inset to documented 45x50 ft but Overture outline remains oversize; belfry/spire chunky pyramid vs tall thin spire in photo, medallion/twin entrances token.
footprintProblem: too-big
Regression check: No regression vs stage-3: 3x16/16 over 8/8 side rhythm added, footprint excess explained; spire silhouette still simplified.
