---
nrhp_ref: '100007007'
name: Miner's Hat
state: idaho
county: shoshone
city: Kellogg
address: 300 East Cameron Ave.
gers_id: 2f03e509-67fa-4360-9ab1-0d82644af280
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.11319625
lat: 47.53631735625
eave_height_m: 3.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007007
  idaho_shpo_form: https://history.idaho.gov/wp-content/uploads/Miners_Hat_100007007.pdf
sculpt: sculpt.py
anchor:
  lon: -116.11319625
  lat: 47.53631735625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000c7ad934440075dc0e120c610a5c44740e926d64e39075dc090769263a1c447406c674e4d38075dc07c9dd497a5c44740415596323a075dc0a530ef71a6c44740dc476e4d3a075dc0a5a6b805a6c447402f6ea3013c075dc0b1c403caa6c44740a659ea6a3c075dc0cfc941bfa5c447400f2fe30140075dc0da8530c8a7c44740929735b140075dc074d42c2ba8c44740bbce2b4341075dc09e53da2ca8c44740678819d041075dc033897ac1a7c44740baf9a12d42075dc05df4baeaa6c447401a19e42e42075dc08d36d8e5a5c44740fc02d59a41075dc0465c001aa5c44740269c27e840075dc0c37de4d6a4c44740c7ad934440075dc0e120c610a5c44740
  bbox:
  - -116.1134145
  - 47.5361752
  - -116.1128114
  - 47.5363823
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007007 — Miner's Hat

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, Stage-5 fix).
Status held: Stage-5 fix applied, awaiting independent re-judge. JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed)

NPS Text/Photos PDFs not digitized (placeholder image returned); evidence from Idaho SHPO nomination form (history.idaho.gov, Miner's_Hat_100007007.pdf) read in cache: 1940 programmatic diner resembling a miner's helmet, circular one-story portion approx. 20 ft diameter, domed asphalt-shingle roof roughly 20 ft tall, flat brim eave, painted-steel carbide headlamp replica over main (southwest) entrance, rectangular 20x40 ft flat-roof addition east with integral two-bay carport on metal poles, vertical wood siding upper walls, clapboard/stone veneer lower, brick chimney and vents on dome, replacement windows.

## Match decision

Chosen point-in-footprint candidate score 90, area 483.9 m2; footprint is merged circle+addition+carport polygon (44.7 m extent incl. carport apron). Historic circle modelled at documented 6.1 m diameter at west end of footprint, addition demoted east, carport slab/columns only; flagged merged, anchor is footprint vertex-mean so model is offset west of origin.
Anchor = footprint ring vertex-mean (-116.11319625, 47.53631735625), never the NRHP point
(-116.11336099999994, 47.53634200000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.1x6.1 m form on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/features
   as documented; lettering not modelled.

Heights eave 3.4 m / total 6.1 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.62, 0.2, 0.16, 1], roof [0.45, 0.44, 0.42, 1], accent [0.85, 0.8, 0.7, 1], texture wood.
Gaps: Circle centre estimated from footprint west arc; headlamp simplified; NPS photos not digitized. Mapillary not used — NPS/SHPO text and photos were sufficient.

## Stage-5 fix (2026-12-30)

Stage-5 fix: Shallow tiered dome (stacked cylinders, not a cone) on wide flat brim, total 6.1 m; stone/clapboard lower and siding upper split on circle and addition; headlamp seated on brim with supports; dome vents and brick chimney seated in dome; carport demoted and shortened to a 3.1 m flat slab on two poles east of addition; plain dark sash. Merged cap stands. FOOTPRINTS/anchor unchanged. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-5.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Independent judge — 100007007 — Miner's Hat

Independent critical judge (did not sculpt this model). Rendered stage-3
(`rounds/stage-3.gltf`) from four rotations (azimuth 45/135/225/315) and
compared against Section 7 text and nomination photos in
`cache-tranche2-4` (Idaho SHPO form/photos for 100007007, whose NPS PDFs are
not digitized), plus the match record in README/sculpt.py. Painter ordering
and untextured wall base colour in the render obscure some openings/materials,
so opening counts and WALL/ROOF/ACCENT/TEXTURE were also read from sculpt.py
geometry. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3;
merged/assumptive footprints capped at footprint<=2.

Scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Domed helmet roof is a steep pointed cone, and the carport slab extends east of the 20x40ft addition making a 25.5m total extent that dwarfs the 20ft circular hat; SHPO photos show a shallow hemispherical dome with wide flat brim and carport along the addition.
footprintProblem: merged — point-in score 90 but 483.9m2/44.7m merged circle+addition+carport polygon, model offset west of anchor; merged cap footprint<=2

Flat brim disc, headlamp block/cylinder over main door, chimney, red current walls/dark shingle roof and addition windows/east door are present; stone-veneer/clapboard/vertical-siding split, dome vents and secondary circle openings are absent. Evidence is Idaho SHPO form/photos (NPS PDFs not digitized), not NPS Section 7/photos.

## Final (stage-5 independent re-judge, 2026-12-30)

Independent re-judge (did not sculpt): rendered `rounds/stage-5.gltf` from
four rotations (azimuth 45/135/225/315) and compared against Section 7 /
SHPO text and nomination photos in `cache-tranche2-4`, plus README/sculpt.py
match record; painter ordering/untextured wall colour obscure some
openings, so counts/materials also read from sculpt.py geometry.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. PASS = mean>=3.5, none<3, footprint>=3;
merged/unsure/too-small footprints capped at footprint<=2.

Final scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Shallow tiered dome on wide flat brim (6.1 m total), stone/clapboard-lower vs siding-upper split, headlamp seated on brim with supports, dome vents/brick chimney and shortened 3.1 m carport slab now read as a miner's hat; dome tiers are stepped, lower-wall stone vs clapboard is a single cream trim, secondary circle openings are absent, and evidence is Idaho SHPO form/photos (NPS PDFs not digitized).
footprintProblem: merged — point-in score 90 but 483.9 m2/44.7 m merged circle+addition+carport polygon, model offset west of anchor; merged cap footprint<=2
Regression: No regression vs stage-3 (2/3/3/3/2): massing/features improved, merged cap unchanged.
