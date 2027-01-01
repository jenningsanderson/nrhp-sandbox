---
nrhp_ref: '100004880'
name: Kirk Hotel, The
state: utah
county: tooele
city: Tooele
address: 57 West Vine St.
gers_id: 40ef22c4-9929-43f6-9251-5d9b8b21ac48
overture_version: 2
status: held
lon: -112.30029872222222
lat: 40.53029684444444
eave_height_m: 10.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004880.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004880.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004880
anchor:
  lon: -112.30029872222222
  lat: 40.53029684444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000005ead24c33b135cc0e3981bc2e74344404d874ecf3b135cc0966e5c10db4344402a2d6d8239135cc060b7befeda4344402a2d6d8239135cc026529acde34344404994073337135cc0262488a9e34344407e62ae5637135cc048a30227db4344401a75633035135cc0fbd7a83ddb434440a32a5c4535135cc08c5fc2b2e34344401a8c6c4235135cc030366387e74344405ead24c33b135cc0e3981bc2e7434440
  bbox:
  - -112.3005255
  - 40.5301207
  - -112.3001214
  - 40.5305102
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: none
---

# 100004880 — Kirk Hotel, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1927-28 three-story brick/cement Kirk Hotel, Ashton & Evans, fireproof, ballroom top story, restaurant/coffee shop, converted apartments 1973. NPS Text/Photos NOT digitized; secondary evidence: three stories brick, corner at Main/Vine, photo alt-text three-story brick corner building. Regular hotel window rhythm inferred, labelled.

## Match decision

Score 110.8 point-in named 'Kirk Hotel', 1092.6m2; strong match.
Anchor = footprint ring vertex-mean (-112.30029872222222, 40.53029684444444), never the NRHP point [-112.30026599999997, 40.53040000000004].
Footprint 1092.6 m2, dist 0.0 m, score 110.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Kirk Hotel'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 10.4 m, total 11.6 m. Eave 10.4m three stories, parapet 11.6; Overture ML 6.2 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Regular three-story hotel bays completed on both street facades (no blank corner), parapet/cornice + floor bands, corner entrance pavilion, ground-floor commercial openings. Form still inferred (nomination not digitized).

## Judge reviews

# Independent judge — 100004880 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Three-story hotel is a near-blank flat block with windows only at one corner; ballroom top story, restaurant/coffee-shop base and corner entrance are inferred/absent.
footprintProblem: none (named point-in-footprint; nomination not digitized, form inferred)

Fix instructions: Obtain photo/nomination evidence; then regular three-story hotel bays on both street facades, parapet/cornice, corner entrance and ground-floor commercial openings.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Nomination not digitized; regular hotel bays now present but ballroom/base/corner entrance inferred
footprintProblem: none
Regression check / justification: Regression: bowtie windows regular rows, flat roof ok, no float. Undigitized, stays HELD.
