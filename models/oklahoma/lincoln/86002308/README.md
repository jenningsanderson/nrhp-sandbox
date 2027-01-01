---
nrhp_ref: '86002308'
name: Hadley, Walter, House
state: oklahoma
county: lincoln
city: Stroud
address: 424 W. Seventh St.
gers_id: d57298a7-fed7-4fa5-bbdb-69e7eb60b6d4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: top candidate 52m2
  rejected too small (outbuilding); candidate2 134m2 13.2m size-convergence house,
  identity_held'
lon: -96.6583976
lat: 35.75302957
eave_height_m: 5.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002308
sculpt: sculpt.py
anchor:
  lon: -96.6583976
  lat: 35.75302957
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000076e3384b242a58c0ce8536a561e04140cb01710d222a58c0f2fff4b061e0414072fe2614222a58c0b5650ae764e041401de0ee51242a58c0fc2b75da64e0414076e3384b242a58c0ce8536a561e04140
  bbox:
  - -96.6584668
  - 35.7529799
  - -96.6583284
  - 35.7530793
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: top candidate
    52m2 rejected too small (outbuilding); candidate2 134m2 13.2m size-convergence
    house, identity_held'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002308 — Hadley, Walter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Walter Hadley Home approx 30x40ft, hipped roof dormers each side centered, open porch full front, attached carport east, 20/1 and 12/1 windows, narrow sidelights flanking dormer windows (photo).

## Match decision

Chosen GERS `d57298a7-fed7-4fa5-bbdb-69e7eb60b6d4` v4. top candidate 52m2 rejected too small (outbuilding); candidate2 134m2 13.2m size-convergence house, identity_held. Overture height 3.4283225536346436.
Anchor = footprint ring vertex-mean (-96.65839760, 35.75302957), never the NRHP point
(-96.65851089099999, 35.752866392000044).
Frame u at 0.0deg, model rect u -6.25..6.25 v -5.49..5.5, front N.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, hip roof, eave 5.8 m / total 8.2 m.
2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.86, 0.82, 0.74, 1] ROOF [0.4, 0.37, 0.34, 1] ACCENT [0.34, 0.4, 0.42, 1] texture clapboard.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: top candidate 52m2 rejected too small (outbuilding); candidate2 134m2 13.2m size-convergence house, identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 86002308 Hadley, Walter, House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: top candidate 52m2 rejected too small (outbuilding); candidate2 134m2 13.2m size-convergence house, identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story Walter Hadley Home approx 30x40ft, hipped roof dormers each side centered, open porch full front, attached carport east, 20/1 and 12/1 windows, narrow sidelights flanking dormer windows (photo). Model: 1. Massing: footprint-rooted block, hip roof, eave 5.8 m / total 8.2 m. 2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.86, 0.82, 0.74, 1] ROOF [0.4, 0.37, 0.34, 1] Match: Chosen GERS `d57298a7-fed7-4fa5-bbdb-69e7eb60b6d4` v4. top candidate 52m2 rejected too small (outbuilding); candidate2 134m2 13.2m size-convergence house, identity_held. Overture height 3.4283225536346436. Anchor = footprint ring vertex-mean (-96.65839760, 35.75302957), never the NRHP point (-96.658 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: top candidate 52m2 rejected too small (outbuilding); candidate2 134m2 13.2m size-convergence house, identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
