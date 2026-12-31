---
nrhp_ref: '100006003'
name: Fillmore Armory
state: utah
county: millard
city: Fillmore
address: 35 West Center St.
gers_id: 0d954c34-3b30-452d-a3d4-d6a150dc0e78
overture_version: 2
status: held
lon: -112.32478844999999
lat: 38.96846279166667
eave_height_m: 7.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006003.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006003.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006003
anchor:
  lon: -112.32478844999999
  lat: 38.96846279166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ffefe3c3c7145cc0492eff21fd7b43401b875517cb145cc0023a820afd7b43404b0bf20ecb145cc0aa42a8f7f97b4340f77c282ccc145cc0d9c644eff97b43405685611bcc145cc05a2e1b9df37b4340091c64edca145cc02aaa7ea5f37b434051e2cee0ca145cc05c8242f3ef7b4340354b5d8dc7145cc0a376bf0af07b434005c7c095c7145cc0bfc579eef37b4340e20a838dc6145cc065c22ff5f37b43409a44189ac6145cc01b4641f0f87b434046b64eb7c7145cc0e089b4e8f87b4340ffefe3c3c7145cc0492eff21fd7b4340
  bbox:
  - -112.3249617
  - 38.9682602
  - -112.3246187
  - 38.9686625
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: none
---

# 100006003 — Fillmore Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1937-38 WPA Utah National Guard armory, concrete frame (plan called brick), drill hall/gym + recreation/dance hall, north elevation pilasters with 1937 plaque on east pilaster. NPS Text/Photos NOT digitized; evidence secondary (Living New Deal/UTNG summary) + footprint; openings inferred PWA Moderne rhythm, labelled.

## Match decision

Point-in-footprint score 90, 1002m2 30x44m; strong match.
Anchor = footprint ring vertex-mean (-112.32478844999999, 38.96846279166667), never the NRHP point [-112.32480799999996, 38.96844100000004].
Footprint 1002.0 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 7.6 m, total 9.8 m. Eave 7.6m drill hall, ridge 9.8 inferred from armory type/footprint; Overture ML 5.1 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Regular pilaster bays + tall narrow windows on long elevations, projecting entrance bay with plaque panel, parapet/cornice articulation. Openings remain inferred (nomination not digitized).

## Judge reviews

# Independent judge — 100006003 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Huge low drill-hall mass has almost no PWA Moderne pilaster/window rhythm, plaque or entrance hierarchy; openings inferred and sparse.
footprintProblem: none

Fix instructions: Add regular pilaster bays and tall narrow windows on north/east, entrance/plaque bay, parapet/cornice articulation; verify against digitized nomination when available.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Nomination not digitized; pilaster/tall-window rhythm and plaque/entrance hierarchy sparse and inferred
footprintProblem: none
Regression check / justification: Regression: flat/low roof ok, bowtie windows, roof-plane overlap at entrance. Undigitized, stays HELD.
