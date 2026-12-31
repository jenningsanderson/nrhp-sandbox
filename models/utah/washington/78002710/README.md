---
nrhp_ref: 78002710
name: Judd, Thomas, House
state: utah
county: washington
city: St. George
address: 269 S. 200 East
gers_id: b12e413c-c1ea-48c5-b90d-7c29a4f0700b
overture_version: 2
status: held
identity_held: true
lon: -113.57872486000001
lat: 37.10215948
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002710.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002710.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002710
anchor:
  lon: -113.57872486000001
  lat: 37.10215948
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000001f14ef5b08655cc06c9ad255158d424024dcbf0d0c655cc05a5df34f158d42409521d8020c655cc0c7951f5d118d424055b4835b08655cc05c55f65d118d42401f14ef5b08655cc0f60d4c6e148d42401f14ef5b08655cc06c9ad255158d4240
  bbox:
  - -113.5788607
  - 37.1020924
  - -113.5786351
  - 37.1022136
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 78002710 — Judd, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1875-76 1.5-story T-plan adobe house plastered/scored as stone, broadside facing street (west), symmetrical front with central door (transom/sidelights), Dixie dormers flush with cornice (three), full-width front porch with molded columns, dentiled entablature, fancy railings and upper balcony rail, three plastered chimneys with sandstone caps, 6/6 upper sash. Photo p.1 viewed front from northwest.

## Match decision

Candidate b12e413c nearest 14.4 m, score 25.6, 266 m2 T-ish trace at 269 S 200 East; identity_held (below 34).
Anchor = footprint ring vertex-mean (-113.57872486000001, 37.10215948), never the NRHP point
[-113.57851378899994, 37.10226112500004]. Footprint 265.9 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: true.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.6 m. Eave 4.4/ridge 7.6 m 1.5 stories + dormers from photo vs ~13 m frontage.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.30, identity-held)

Three Dixie dormers enlarged/ornate flush with cornice (wide trim cheeks,
pediment caps, side columns), full-width porch balcony rail strengthened
with end rails and dentil brackets, plastered trim chimneys seated/to
scale, denser side bays. Identity stays HELD. FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity-held: cache photo/text prove the T-plan plastered adobe house with three Dixie dormers and full-width porch/balcony, but do NOT prove this 266 m2 trace (score 25.6) is that house, so identity stays HELD. Model dormers are small/plain vs ornate flush Dixie dormers and balcony rail is weak.
footprintProblem: unsure-match
Regression check: Porch open with columns/railing, three chimneys present, windows regular; no floating features. Dentiled entablature/fancy railings simplified.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Cream plaster wall plausible; footprint identity unproven despite form convergence. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Identity-held: cache proves T-plan plastered adobe house with three Dixie dormers and full-width porch/balcony but does NOT prove this 266 m2 trace (score 25.6) is that house, so identity stays HELD.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: flush Dixie dormers, full-width porch with columns/balcony rail now read at az180/270, three chimneys; no floating features.
Justification: Cream plaster palette plausible; scores reach mean bar but footprint-fit/identity gate fails, ships held.
