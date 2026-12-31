---
nrhp_ref: '05001626'
name: Erickson, Hilda, House
state: utah
county: tooele
city: Grantsville
address: 247 W. Main St.
gers_id: ebf5e381-4d91-408d-b6d1-dca38824c212
overture_version: 4
status: held
lon: -112.47184911666666
lat: 40.5996658
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001626.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001626.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001626
anchor:
  lon: -112.47184911666666
  lat: 40.5996658
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e6817e95321e5cc04fe4ee18c34c44407af601ed331e5cc05beecc04c34c4440f14009d8331e5cc0f790f0bdbf4c4440640223d4311e5cc0e58123dcbf4c44402e7997e6311e5cc01fd61bb5c24c44405de38e92321e5cc025db0aabc24c4440e6817e95321e5cc04fe4ee18c34c4440
  bbox:
  - -112.4719193
  - 40.5996015
  - -112.4717913
  - 40.5997039
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 05001626 — Erickson, Hilda, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1915 one-story frame/brick Arts & Crafts bungalow, stucco tan, brown brick piers/half walls + east chimney corbelling, low-pitched roof small front gable attic vent, perpendicular rear gable, full-width north porch concrete steps/deck, symmetrical facade fixed windows flanking door, rear extension recessed west. NPS Text Sec.7 + Photos viewed.

## Match decision

REASSIGNED by size: candidates ebf5e381 (8.5m,110m2) vs 946a8272 (8.9m,172m2) near-tie; chosen 110m2 converges with 1,124 sq ft main floor (104m2), larger rejected as neighbour/addition mass. Identity held.
Anchor = footprint ring vertex-mean (-112.47184911666666, 40.5996658), never the NRHP point [-112.47173604899996, 40.59955108300005].
Footprint 110.0 m2, dist 8.5 m, score 31.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 3.4 m, total 5.6 m. Eave 3.4m, ridge 5.6 from photos; Overture ML 4.4 approx total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Brick piers slimmed + half-wall, full-width porch deck/steps, symmetrical facade windows densified, front gable vent, east chimney corbelling/seated. Identity held.

## Judge reviews

# Independent judge — 05001626 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Bungalow porch/low roof read, but brown brick piers become solid slabs and symmetrical fixed windows/front gable vent are sparse.
footprintProblem: unsure-match (near-tie candidates, chosen 110 m2 by size, score 31.5)

Fix instructions: Verify identity; slim brick piers/half-walls, full-width porch deck/steps, symmetrical facade windows, front gable vent and east chimney corbelling.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Porch/piers read but symmetrical fixed windows/front gable vent sparse bowties
footprintProblem: unsure-match (near-tie candidates, chosen 110 m2 by size, score 31.5)
Regression check / justification: Regression: bowtie windows, piers grounded, low roof silhouette ok. Identity unproven, HELD.
