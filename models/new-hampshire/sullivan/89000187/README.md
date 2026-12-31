---
nrhp_ref: 89000187
name: South Congregational Church
state: new-hampshire
county: sullivan
city: Newport
address: 58 S. Main St.
gers_id: 38a32e27-9bce-47a0-9213-6daad100c5e2
overture_version: 3
status: finished
lon: -72.1700582
lat: 43.3609178
eave_height_m: 9.5
total_height_m: 30.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000187
sculpt: sculpt.py
anchor:
  lon: -72.1700582
  lat: 43.3609178
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c21f3471e10a52c0fd474b8a34ae4540397ea834e20a52c04302469737ae454091bd39b7e40a52c0cceb884336ae4540af1e9cf4e30a52c06fefbf3a33ae4540f579d67fe70a52c0e1deeb5a31ae454078753348e60a52c0ae0be47e2cae45404b62ff2be10a52c0e831ca332fae454010786000e10a52c08f4825862eae4540dc3f602fde0a52c017cad30330ae4540706fc850df0a52c0aa49f08634ae4540f8664062e00a52c015d2d0f533ae4540bd06d8a2e00a52c026512ff834ae4540c21f3471e10a52c0fd474b8a34ae4540
  bbox:
  - -72.1703796
  - 43.3607329
  - -72.1698111
  - 43.3610715
publishable: true
held_reason: null
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 91b43ba4-17e2-4eb4-9131-0676409844f7
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000187 — South Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1823 Federal brick church, granite foundation slate roof, west facade 5 bays blind arcades white imposts, 6 bays sides, triple-portal pavilion pedimented, 6-panel doors pilasters fanlights granite steps, 12/12 windows blinds, flushboard pediments ovoid window, guttae/bracket cornice; four-stage tower: clapboard base circular openings, open arched belfry balustrade urns, octagonal drum louvered arches, smaller octagonal drum oval panels, bulbous roof copper ball/spindle weathervane, Revere bell. Rear/south 1.5-story brick chapel addition perpendicular + 1987 1-story addition. Parsonage north separate contributing building not modelled. Photos 1/3 viewed.

## Match decision

Chosen 38a32e27 score41.2 dist23.8m name-sim 1.00 'South Congregational Church' area880.7m2 church+additions; confident. Rejected 9920255d 218.6m2 north = parsonage, 7617a6fb/4232da0f fragments/other buildings.
Anchor = footprint ring vertex-mean (-72.1700582, 43.3609178), never the NRHP point [-72.17014681399996, 43.361276702000055].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs per nomination dimensions, u at 0.0°.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: chimneys, bands, steps, dormers/porch/tower detail as documented; lettering not modelled.
5. Fix round (stage-5, awaiting re-judge): west-facade blind arcades with white imposts added flanking the triple-portal pavilion; side elevations given pilasters between the 6 bays plus impost string course for blind-arcade rhythm; chapel/1987 additions tidied with regular window rows, a door and eave bands.

Heights eave 9.5 m / total 30.0 m (two-story church eave/ridge + four-stage tower total from photos proportion). Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 89000187 South Congregational Church
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Model the west facade blind arcades with white imposts instead of plain window rows, and tidy the south/rear addition massing.
footprintProblem: complex

Four-stage tower (clapboard base, open arched belfry, two octagonal drums, bulbous cone cap with spindle) is the correct Federal silhouette.
Triple-portal front with fanlight arches, ovoid gable disc, bracket cornice band and brick/white palette present.
Side elevations are generic two-level windows, not 6-bay blind-arcade rhythm; chapel/1987 additions are crude shed/gable blocks.
Named footprint includes additions; parsonage correctly excluded.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Tower drums are blank (no louvered/oval openings) and cap is a plain cone, not bulbous with ball/spindle.
footprintProblem: complex
Independent re-judge: west blind arcades with white imposts flanking the triple portal, side pilaster/impost rhythm and regular chapel/1987 addition windows address the stage-3 discrepancy without irregular-window regression.
Four-stage tower, pedimented pavilion, ovoid disc and brick/white palette remain the correct Federal silhouette; additions are tidier though still plain blocks.
Mean improves 3.40 -> 3.60 and clears the pass bar.
