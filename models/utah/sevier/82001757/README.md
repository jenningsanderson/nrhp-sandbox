---
nrhp_ref: 82001757
name: Johnson, Martin, House
state: utah
county: sevier
city: Glenwood
address: 45 W. 400 South
gers_id: 0e9ce1ed-9de4-4d81-8992-03223efd8363
overture_version: 5
status: held
lon: -111.9910385
lat: 38.7573208
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001757.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001757.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001757
anchor:
  lon: -111.9910385
  lat: 38.7573208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000923f18786eff5bc08cb0f215ee6043408dd0cfd46bff5bc02da8b926ee604340460a65e16bff5bc013e4b1b0f16043404a79ad846eff5bc073ecea9ff1604340923f18786eff5bc08cb0f215ee604340
  bbox:
  - -111.9911205
  - 38.7572658
  - -111.9909565
  - 38.7573758
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 82001757 — Johnson, Martin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

1.5-story adobe Type IIB pair-house (c.1884), two rooms deep, gabled T section with front bay window perpendicular to main house, Gothic Revival cross gable asymmetrically over main entrance, Doric porch columns, plain gable cornice returns, scroll-cut bargeboards, pedimented window heads. NPS Text Sec.7 + photo viewed; facade taken as north to 400 South.

## Match decision

Point-in-footprint, score 90, 166.9m2 14.2x12.2m at 45W400S. Strong match; facade orientation inferred from address.
Anchor = footprint ring vertex-mean (-111.9910385, 38.7573208), never the NRHP point [-111.99097694799997, 38.757335193000074].
Footprint 166.9 m2, dist 0.0 m, score 90.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.8 m. Eave 3.6m 1.5-story, ridge 6.4, cross gable 6.8 from photo; Overture ML 4.8 between eave/ridge.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): front bay window made legible (three faces, balcony deck/rail above), Gothic cross gable seated over entrance with gothic window, Doric porch with shed roof, pedimented window heads, foundation band, regular side sash, chimney on ridge. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/2/2/3/4 = 2.80 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 82001757 Johnson, Martin, House

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Identity features — front bay window perpendicular to the main house, Gothic Revival cross gable asymmetrically over the entrance, Doric porch and scroll-cut bargeboards — are barely legible; the main elevations are blank tan walls with two slit windows and the cross gables read as detached roof shards.
footprintProblem: none

## Fix instructions
1. Model the projecting front bay window (two-story bay with balcony above per photo) on the north facade and the asymmetrical cross gable over the entrance.
2. Add Doric-column porch, pedimented window heads, plain cornice returns and scroll bargeboards.
3. Regular sash windows on side elevations at photo scale; adobe/stucco walls with stone foundation band.
4. Clean up roof intersections so T-plan gables join the main roof without floating shards.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Bay window, Gothic cross gable and Doric porch are legible in opposite view but small/mangled against the dominant main roof; scroll-cut bargeboards and pedimented heads do not read.
footprintProblem: none
Regression check: Identity features and regular side sash improve on stage 3's blank walls; regression: porch/bay detail is cluttered at small scale, no floating parts. Detail: balcony rail and gothic window present.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
