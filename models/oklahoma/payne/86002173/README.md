---
nrhp_ref: '86002173'
name: Murphy House
state: oklahoma
county: payne
city: Stillwater
address: 419 S. Monroe
gers_id: 35e0b88b-2f43-475f-b241-cc09bacaa7b9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held nearest rejected too-small
lon: -97.07159323
lat: 36.11683573
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002173
sculpt: sculpt.py
anchor:
  lon: -97.07159323
  lat: 36.11683573
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000493ab995944458c088da9145f50e4240dee28684944458c0a54929e8f60e4240f51e1d0d964458c0b7b41a12f70e4240e9143f21964458c035ae241ef50e4240efd412e1954458c08fb16e17f50e42400129fbf8954458c0e9d495cff20e4240f55267a4944458c0e9a683abf20e4240d2d8a898944458c054573ecbf30e4240136c1272944458c06b990cc7f30e4240e4e7757a944458c0fb3f87f9f20e4240eabe524c944458c0138255f5f20e4240d86a6a34944458c08edf803bf50e4240493ab995944458c088da9145f50e4240
  bbox:
  - -97.0716632
  - 36.1167807
  - -97.0715457
  - 36.116915
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held nearest rejected too-small
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002173 — Murphy House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held nearest rejected too-small. No judge scores claimed; awaiting independent judge.

## Evidence

Murphy House large eclectic two-story native sandstone cottage with basement, steep gable roof, large front gable with elongated 4/4 + six-light + flanking four-light windows, asymmetrical paired/single 4/4 sash, covered west porch with enclosed second floor above, exterior north end-wall chimney + interior chimney, one-story SE kitchen corner. Text read, photo viewed.

## Match decision

Chosen GERS `35e0b88b-2f43-475f-b241-cc09bacaa7b9` v2, score 32.4, dist 7.6 m,
area 124.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 57.1m2 rejected too small (garage/cottage); 124.1m2 11x15m at 7.6m fits large house - identity_held.
Anchor = footprint ring vertex-mean (-97.07159323, 36.11683573), never the NRHP point
(-97.07146603899997, 36.116802706000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.7×13.2 m block on footprint axes
   (u at -64.4°, front at +v bearing 90°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 6.6 m / total 10.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: nearest rejected too-small") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 86002173 Murphy House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest rejected too-small
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Murphy House large eclectic two-story native sandstone cottage with basement, steep gable roof, large front gable with elongated 4/4 + six-light + flanking four-light windows, asymmetrical paired/single 4/4 sash, covered west porch with enclosed second floor above, exterior north end-wall chimney + interior chimney, one-story SE kitchen corner. Text read, photo viewed. Model: 1. Massing: footprint-rooted 16.7×13.2 m block on footprint axes (u at -64.4°, front at +v bearing 90°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 32.4, dist 7.6 m, area 124.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 57.1m2 rejected too small (garage/cottage); 124.1m2 11x15m at 7.6m fits large house - identity_held. Anchor = footprint ring vertex-mean (-97.07159323, 36.11683573), never the NRHP point (-97.07146603 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest rejected too-small
footprintProblem: too-small
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Murphy House large eclectic two-story native sandstone cottage with basement, steep gable roof, large front gable with elongated 4/4 + six-light + flanking four-light windows, asymmetrical paired/single 4/4 sash, covered west porch with enclosed second floor above, exterior north end-wall chimney + interior chimney, Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 612->618, bbox [20.4, 10.8, 22.1]->[20.4, 10.8, 22.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
