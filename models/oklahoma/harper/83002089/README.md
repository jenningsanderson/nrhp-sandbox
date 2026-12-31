---
nrhp_ref: '83002089'
name: Page Soddy
state: oklahoma
county: harper
city: Buffalo
address: SE of Buffalo
gers_id: 05490fd8-07b7-4714-8f82-63fad2ab605f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held assumptive, footprint shorter
  than nomination
lon: -99.54784765
lat: 36.76857165
eave_height_m: 2.7
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002089
sculpt: sculpt.py
anchor:
  lon: -99.54784765
  lat: 36.76857165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b03fe48810e358c0161e8f7461624240fef3346010e358c0b15e56725f624240b1b849560fe358c0e74306a85f6242406304f97e0fe358c04b033faa61624240b03fe48810e358c0161e8f7461624240
  bbox:
  - -99.5478842
  - 36.7685378
  - -99.5478111
  - 36.7686055
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held assumptive, footprint shorter
    than nomination
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002089 — Page Soddy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1902 one-story sod house 16x34 ft, 30-inch sod walls concrete-coated and whitewashed, shingled hipped roof, front door east, back door west, 2x2 double-hung window in each end, concrete slab porch west; photo shows small white hip-roof cottage in trees.

## Match decision

Chosen GERS `05490fd8-07b7-4714-8f82-63fad2ab605f` v4, score 17.0, dist 23.0 m,
area 38.9 m², sources Microsoft ML Buildings.
only candidate 23.0 m, 6.8x5.7 m vs nomination 10.4x4.9 m, score 17.0; assumptive nearest<=25 m rural site; identity_held.
Anchor = footprint ring vertex-mean (-99.54784765, 36.76857165), never the NRHP point
(-99.54786015599996, 36.768811491000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.8×5.7 m block (centre offset -0.0,-0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 2.7 m / total 4.1 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): thick sod walls/whitewash bands, slab porch. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 83002089 Page Soddy
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: only candidate 23m away score 17 identity_held, footprint 6.8x5.7m vs documented 16x34ft (4.9x10.4m) so proportions are squat; sod wall thickness/whitewash only suggested
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Small white hip-roof cottage with end windows/doors matches photo generally, but length is halved in proportion and concrete slab porch barely reads.
Regression/detail check: End windows regular, no spurious chimney/dormers/spire; porch detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2/2.5/3.5/2 = 2.60
Verdict: HELD
Largest discrepancy: only candidate 23m away score 17 identity_held, footprint 6.8x5.7m vs documented 16x34ft (4.9x10.4m) so proportions are squat; sod wall thickness/whitewash only suggested
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (thick sod walls/whitewash bands, slab porch). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
