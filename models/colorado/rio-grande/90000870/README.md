---
nrhp_ref: 90000870
name: El Monte Hotel
state: colorado
county: rio-grande
city: Monte Vista
address: 925 First Ave.
gers_id: 7d2aa6f8-e8c8-4527-a5e0-85a4652a6576
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.14613392777778
lat: 37.5807901
eave_height_m: 10.5
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000870.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000870.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000870
sculpt: sculpt.py
anchor:
  lon: -106.14613392777778
  lat: 37.5807901
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000cad46e055e895ac0c6dbeff55aca4240fdaa121b62895ac084ec61d45aca4240da194bfd61895ac0b8f072c751ca42409278793a57895ac059445e2052ca4240b6f2374657895ac0337678be55ca42402752f58656895ac0da722ec555ca424098970d7c56895ac0d61d8b6d52ca42409f5d19af54895ac04d96a47c52ca42404c76c7bd54895ac033141c0357ca424069b74c3c56895ac07ada86f656ca4240a473d94356895ac03727405e59ca4240fc500e0b5a895ac0b576363f59ca4240026d06135a895ac0484442a55bca42403c09b65b5c895ac07ecdcd925bca42406c8d52535c895ac0b51a12f758ca4240e202d0285d895ac00e1e5cf058ca42405964e0255d895ac0d34d621058ca42409a39c9fb5d895ac02c51ac0958ca4240cad46e055e895ac0c6dbeff55aca4240
  bbox:
  - -106.1466129
  - 37.5806207
  - -106.1457937
  - 37.5809218
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000870 — El Monte Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; U-plan simplified rectangle, 1973 additions included in footprint. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1930 three-story Spanish/Pueblo stucco-brick hotel central block flanked wings U-plan upper floors, symmetrical facade 20-pane casements storefront windows, vigas, tiled roof elements curvilinear gable 3 arched openings, marquee log ends. Photo 1 viewed: 3-story stucco hotel storefronts.

## Match decision

Chosen GERS `7d2aa6f8-e8c8-4527-a5e0-85a4652a6576` v4, score 90.0, dist 0.0 m,
area 1845.3 m², name None, sources ['Microsoft ML Buildings']. point-in score90.
Anchor = footprint ring vertex-mean (-106.14613392777778, 37.5807901), never the NRHP point [-106.14595937299998, 37.58069051900003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 71.7×32.4 m block on footprint axes (u at 1.2°,
   front at +v), flat roof, eave 10.5 m / total 11.6 m.
2. Openings/features: 9 front bays, 3 floor(s), features: parapet canopy arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.78, 0.68, 0.55, 1] roof [0.62, 0.36, 0.28, 1],
   texture stucco/brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 90000870 El Monte Hotel

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: U-plan central block/wings, vigas, curvilinear gable with arched openings, marquee and storefront rhythm absent; model is a huge 3-story rectangular slab under a red pyramid roof including 1973 additions.
footprintProblem: complex footprint 1845m2 rectangle; U-plan simplified, additions included
