---
nrhp_ref: 05000594
name: George Hotel
state: utah
county: millard
city: Kanosh
address: 100 N. Main
gers_id: 84705401-fcd2-431e-9d20-d38adb81cdb9
overture_version: 1
status: held
lon: -112.4373113375
lat: 38.8017618625
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000594
anchor:
  lon: -112.4373113375
  lat: 38.8017618625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ba4505f3fc1b5cc05aa54f06a2664340721d3e44fe1b5cc066dd3f16a266434007f41d57fe1b5cc02642d94a9e66434043cdebe3fc1b5cc0854a123a9e664340256f25e0fc1b5cc079268f029f664340147d9983fb1b5cc0d82ec8f19e66434085c2b178fb1b5cc06ccec133a1664340d8a3cbf6fc1b5cc036453646a1664340ba4505f3fc1b5cc05aa54f06a2664340
  bbox:
  - -112.4373987
  - 38.8017037
  - -112.4372236
  - 38.8018215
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

# 05000594 — George Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1887 1.5-story T-shaped crosswing random sandstone ashlar, primary section faces west to Main, rear wing centered east, symmetrical tripartite west facade, central entrance with stained-glass transom, semi-octagonal bay windows flanking, dentillated cornice, gabled dormers, 2/2 sash heavy stone headers, brick chimneys at gable apexes. NPS Text Sec.7 + Photos viewed.

## Match decision

REASSIGNED: top candidate f14d13de 13.8m2 sliver rejected; chosen 84705401 (36.0m, 151.5m2) outline is exactly T-plan: west N-S block + centered east rear wing, size/plan convergence with Sec.7; NRHP point 35m SW in street. Identity held.
Anchor = footprint ring vertex-mean (-112.4373113375, 38.8017618625), never the NRHP point [-112.43771417099998, 38.801626601000066].
Footprint 151.5 m2, dist 36.0 m, score 4.0, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.2 m. Eave 5.6m, ridge 8.2 from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Symmetrical tripartite west facade strengthened: central door transom, enlarged flanking semi-octagonal bays with glazing, extra gabled dormers, dentil/bracket cornice + stone-header band, regular sash in gaps. Footprint identity remains held (cannot verify from cache).

## Judge reviews

# Independent judge — 05000594 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: T-plan is right but tripartite west facade, flanking semi-octagonal bays, gabled dormers and dentillated cornice are weak/absent; windows very sparse.
footprintProblem: unsure-match (reassigned, 36.0 m, score 4.0; T-plan convergence only)

Fix instructions: Verify footprint identity, then build symmetrical west facade with central door/transom, two semi-octagonal bays, dormers, stone headers and cornice; regular 2/2 sash.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Tripartite west facade with flanking semi-octagonal bays still does not read; dormers/cornice weak
footprintProblem: unsure-match (reassigned, 36.0 m, score 4.0; T-plan convergence only)
Regression check / justification: Regression: bowtie/sparse windows, chimneys seated, T silhouette ok. Identity unproven in cache, stays HELD.
