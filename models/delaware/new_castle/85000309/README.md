---
nrhp_ref: '85000309'
name: Howard High School
state: delaware
county: new_castle
city: Wilmington
address: 13th and Poplar Sts.
gers_id: 64112a6e-0c89-4533-872b-e7403d3c65e4
overture_version: 1
additional_gers_id: 2a778aef-05a0-4257-a258-de01b65b88c6
additional_overture_version: 3
status: finished
lon: -75.54131855641026
lat: 39.74653279230769
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000309
anchor:
  lon: -75.54131855641026
  lat: 39.74653279230769
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002800000020ad7b759fe252c046eee9ea8edf4340a83462669fe252c0ab5736188fdf434022f6aee6a5e252c09cc5e63e94df434022c89cc2a5e252c09c4f1dab94df4340056d72f8a4e252c0a8b51fdf94df434011bf0754a4e252c0fa3779db96df434028887082a5e252c0dc0429c297df4340949a875da5e252c0828b153598df4340cf6a813da6e252c01d3636e098df43401c7bf65ca6e252c0ac66e77e98df43400333f0eda7e252c00b0dc4b299df4340c85cbe9aa8e252c04717409d97df4340c8d2872ea8e252c0b900344a97df43400fad5ffaa8e252c001b969d894df4340389f3a56a9e252c0d795e01e95df4340c76d8f39aae252c04a719f6692df4340df6a42ffa9e252c07ac7293a92df43406101a7d2aae252c08dc8c1b68fdf4340910f7a36abe252c00aa2ee0390df434037f28af1abe252c0db3d2fcb8ddf434020b6f468aae252c0a61600998cdf434061a5828aaae252c0e24856348cdf43407aeaecbfa9e252c000d8ca958bdf4340503d2d9aa9e252c07ddf09078cdf4340bde5eac7a6e252c0e33a21cf89df43406915a2e8a6e252c049ec246c89df434000e1e8cfa3e252c091a45afa86df43403b6f63b3a3e252c04a3a144f87df434048f8dedfa0e252c0c8d7f91285df4340b4661a03a1e252c0878c47a984df43407ef73361a0e252c0930cef2884df434072a83a3fa0e252c0ec996f8e84df434043273a819fe252c0daa447f883df4340e4dc81959ee252c0c9810d3e83df434097fdbad39de252c086a0b48185df434062eaf8799de252c0911a248e86df43402da924fc9ce252c0085ff30588df4340672b2ff99fe252c0cbb09b638adf434038f2e5aa9ee252c03afeb04a8edf434020ad7b759fe252c046eee9ea8edf4340
  bbox:
  - -75.5417446
  - 39.7461927
  - -75.5408316
  - 39.746878
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000309 — Howard High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf`. Rounds stage-1 massing, stage-2 openings, stage-3 materials/refinement (= candidate), pending independent judge; status held.

## Evidence
1927 Classical Revival (Betelle), filled-L, red brick Flemish veneer, concrete foundation; west front symmetrical: 3 arched institutional doors Tuscan half-columns, Ionic-column entry entablature dentils/rosettes, Howard High School nameplate, 8/12 windows above; banks windows both sides (1st recessed 6/9 under brick arches, 2nd 9/9), projected end sections brick pilasters + concrete tablets Lincoln (N) / O.O.Howard (S); concrete belt courses, plain cornice. South banks classroom windows, basement lit by slope; east rear copper bay 2nd level, open arcade connector to rear shop/annex; north alley irregular, auditorium opaque windows. Included: school + rear annex 1927 expanded 1940/54; EXCLUDED 1970s vocational building (walkway). Photos: south elevation+walkway to new bldg, rear+annex arcade arched windows.

## Match decision
Two footprints both ~full NRHP-polygon overlap: main named 64112a6e score84.9 dist3.1 2613.8m2 + east annex 2a778aef score59.4 dist10.3 1959m2 height7.57; huge 11465m2 southern complex (1970s vocational) rejected/excluded per nomination. Anchor=main ring vertex-mean; annex offset in uv. Identity confident main, annex probable.
Chosen GERS 64112a6e-0c89-4533-872b-e7403d3c65e4, 2a778aef-05a0-4257-a258-de01b65b88c6; area(s) [2613.8, 1959.0] m2, Overture height(s) [None, 7.565975189208984]. Anchor = footprint ring vertex-mean (-75.54131855641026, 39.74653279230769), unverified. No Mapillary used.

## Model / stages / heights
1. Massing rooted in footprint (u depth ESE at -28°, v along front). 2. Openings/features per Section 7/photos. 3. Materials/trim/cornice refinement.
Heights eave 10.2 m, total 11.0 m from storeys/photo proportions (Overture height noted above where present).
Uncertainties: unseen/rear elevations follow documented rhythm; inferred internal splits (penthouse/wing/annex) labelled in sculpt.py; lettering/signage not modelled; curved storefronts/canopies approximated straight.

## Stage-5 fix (HELD, judge NJ26 3.0, materials 2.5)
Palette inversion fixed: ACCENT is now dark glazing (was cream, washing out every opening); copper rear bay modelled separately in copper (ROOF colour repurposed, flat roof slabs in dark accent) with cap, panelled sill and dark glazed panels. Annex refitted to its 1,959 m2 footprint polygon as six rectangles summing ~1,938 m2 (was ~2,176 m2); annex south/east elevations now two floors of large rectangular window banks per Photo 4 (was arched); open arcade connector rebuilt as slab on columns with arched openings on a recessed back wall (was solid block); projected west end sections with brick pilasters strengthened. Candidate = rounds/stage-5.gltf (cmp verified), render checked; status remains held pending re-judge.

## Judge reviews

# Judge — 85000309 Howard High School (separate critical judge NJ26)

Final scores: 3.0/3.5/3.0/2.5/3.0 = 3.0
Verdict: HELD
Largest discrepancy: Cream accent palette makes all windows and the copper rear bay cream/white instead of dark glazing and copper.
footprintProblem: too-big

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident for the main school, probable for the annex — two footprints with near-full NRHP-polygon overlap, 1970s vocational complex correctly excluded; photos confirm south classroom banks, rear copper bay, arched arcade connector and annex. Filled-L main massing, triple arched west doors, regular classroom banks, belt courses, nameplate/tablet blocks and entry columns are present. But annex rectangles cover ~2,176 m2 vs the 1,959 m2 annex footprint (+11%, main +3.5%), the open arcade is a solid block, annex south arched windows replace the photographed two floors of large rectangular banks, end-section pilasters/projection are weak, and the copper bay is a plain box. Materials palette: red-brick wall and cream trim are right, but ACCENT is cream and is the default window material as well as the copper-bay material — a palette inversion that also washes out every opening. Fix accent to dark glazing (copper separately), then annex footprint/arcade.

## Re-judge NR23 (independent, stage-5; candidate.gltf cmp-identical to rounds/stage-5.gltf)
Re-judge scores: 3.5/3.5/3.0/3.5/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Arcade connector is a slab on columns with arched openings on a recessed back wall, not the photographed solid brick arcade with tall arched openings (and the annex west arched windows are missing).
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Identity: confident for main school, probable for annex — two footprints with near-full NRHP-polygon overlap, 1970s vocational complex correctly excluded; photos confirm south classroom banks, rear copper bay, arched arcade and annex rectangular rear banks. Stage-5 fixes verified, no regression: accent is now dark glazing (palette inversion fixed), copper rear bay modelled separately in copper palette with cap/sill/dark glazed panels, annex refitted to ~1,889 m2 of rectangles vs 1,959 m2 footprint (main ~2,705 m2 vs 2,613.8 m2, +3.5%), annex south/east two floors of large rectangular banks per Photo 4, arcade opened up, projected west end sections/pilasters strengthened. Materials scored from sculpt.py palette (red-brick wall texture, cream concrete trim, dark glazing, copper), not the beige flat render; roof slabs in dark accent and belt courses only on the west block are deductions. Borderline pass at exactly 3.5: tablets/nameplate are blank blocks, south bank rhythm is generic-regular (12 banks), annex lacks belt/cornice bands.
