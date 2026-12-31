---
nrhp_ref: '07001172'
name: Davis, David E. House
state: utah
county: tooele
city: Rush Valley
address: 400 E. UT 199
gers_id: 18f6debb-fc5c-4d03-8df5-f07236d97e54
overture_version: 5
status: held
lon: -112.440032275
lat: 40.33712145
eave_height_m: 5.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001172
anchor:
  lon: -112.440032275
  lat: 40.33712145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000002b452ad2a1c5cc06823d74d292b4440325294f0291c5cc0ace28dcc232b44408023264d281c5cc04d648b49242b444086257909291c5cc008a5d4ca292b444002b452ad2a1c5cc06823d74d292b4440
  bbox:
  - -112.4401048
  - 40.33703
  - -112.4399598
  - 40.3372129
publishable: false
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 07001172 — Davis, David E. House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1883-85 brick crosswing/central-passage house, stone foundation, gable roof asphalt (orig cedar), 6/6 sash, full-width front porch ~10ft deep six wood posts on nailer board, rear wing chimney retained (gable chimneys removed), frame outbuildings not modelled. NPS Text Sec.7 amendment + Photos viewed.

## Match decision

REASSIGNED: top b768310d 102m2 rejected; chosen 18f6debb (42.9m north of NRHP road point, 163.9m2 diagonal rectangle) crosswing size/orientation convergence north of UT-199. Identity held.
Anchor = footprint ring vertex-mean (-112.440032275, 40.33712145), never the NRHP point [-112.44002759199998, 40.33664282900003].
Footprint 163.9 m2, dist 42.9 m, score 0.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.4 m, total 8.4 m. Eave 5.4m, ridge 8.4 from photos; Overture ML 2.0 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Full-width ~10ft front porch rebuilt open with six posts/deck/rail (not awning), regular 6/6 sash densified, stone foundation band, rear-wing chimney seated only. Identity held.

## Judge reviews

# Independent judge — 07001172 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Crosswing mass reads but full-width 10 ft front porch with six posts is reduced to a small awning; 6/6 sash sparse and brick beige.
footprintProblem: unsure-match (reassigned, 42.9 m, score 0.0)

Fix instructions: Verify identity; build full-width porch/posts, regular 6/6 sash, stone foundation and rear-wing chimney only.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Full-width six-post porch still a small awning; 6/6 sash sparse
footprintProblem: unsure-match (reassigned, 42.9 m, score 0.0)
Regression check / justification: Regression: bowtie windows, no float, crosswing silhouette ok. Identity unproven, HELD.
