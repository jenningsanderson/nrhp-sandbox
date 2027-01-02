---
nrhp_ref: '79001692'
name: Cherokee County Courthouse
state: north-carolina
county: cherokee
city: Murphy
address: Peachtree and Central Sts.
gers_id: 3a5a9da4-853e-499c-8697-6fa8ecdf3721
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held reassigned: top candidate is neighbouring Carnegie
  library, chosen named courthouse footprint merged with 2013 expansion'
lon: -84.03290833170732
lat: 35.087055702439024
eave_height_m: 9.0
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001692.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001692.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001692
sculpt: sculpt.py
anchor:
  lon: -84.03290833170732
  lat: 35.087055702439024
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002a000000d168bcbe200255c09babe639228b41408ab95add200255c0420af9fb208b414084e51945200255c0efdd8bd4208b414031fec753200255c01faadf3b208b4140317491e71f0255c05b385a1f208b414079680eff1f0255c02c723e2b1f8b4140d29c06561f0255c0f0879fff1e8b4140f0fd68931e0255c092fb67171d8b414033839d071c0255c01f20a9cf1f8b414039fbb9571c0255c013fc2598208b414075722b291c0255c02a807390218b4140d466f73f1b0255c0cb8ba779228b41402820370d1b0255c09b4fc2f1218b414029ca4a38190255c02f6585c7238b414005c655c0180255c0ad44ea87228b4140299fd44d180255c053cbd6fa228b41402fe9de79180255c0b8904770238b4140a1ec7772170255c0700c5c79248b41407d5bb054170255c0cab3812a248b4140ee2d9bef160255c023410290248b414060e97c78160255c01e9e6f55238b414072e778bb140255c0527de717258b414037b52220150255c03478a922268b4140fb57569a140255c0cef4b7a9268b41403da30804150255c069290fc1278b414084f6459d140255c015b5ea29288b4140f4ed6eaf160255c0ad7b759f2d8b414024134b25170255c01e3757282d8b4140ca3d1350170255c0067fbf982d8b414058d581621a0255c020cdfd7a2a8b4140d52478431a0255c02676c8282a8b4140ec3598e11a0255c01a868f88298b4140b1a71dfe1a0255c06ee00ed4298b41401bf67b621d0255c0f254d169278b41404419051c1d0255c0e03197af268b41404a46cec21e0255c0f3469c04258b41407999bc5c1f0255c0db32e02c258b4140ccae20721f0255c03522bd4d248b4140377980dd1f0255c064d46b69248b4140e4912eec1f0255c06b2112cf238b414060de8893200255c0114cdaf9238b4140d168bcbe200255c09babe639228b4140
  bbox:
  - -84.0332559
  - 35.0868253
  - -84.0325075
  - 35.0873298
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held reassigned: top candidate is neighbouring
    Carnegie library, chosen named courthouse footprint merged with 2013 expansion'
  sculptor_agent: 133097a7-0288-4fa5-a26a-ad4dbf7b8fd7 ncF
  judge_agent: b574e50a-6aa2-4739-944a-6d04b67ccd6c J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001692 — Cherokee County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1926-27 Cherokee County Courthouse, Murphy: two-story blue-gray marble Neoclassical Revival, five-bay diagonal entrance pavilion, tetrastyle Corinthian portico, tan-stone cornice, monumental cupola rising two stories above roof with balustrade/urns, louvered round-arch cupola openings, copper lantern. NPS PDFs placeholders; NC HPO thematic nomination extract (files.nc.gov CE0002) + web read, no photos viewed. 2013 expansion inside footprint not marble-clad.

## Match decision

Chosen GERS `3a5a9da4-853e-499c-8697-6fa8ecdf3721` v3. IDENTITY CORRECTION identity_held: top candidate 106.9/479m2 named Cherokee County Historical Museum is the separate 1919 Carnegie library at 87 Peachtree next door (town tour), NOT the courthouse - explicitly rejected despite point-in-footprint (NRHP point falls in museum). Chosen named Cherokee County Courthouse footprint score 49.7, dist 15.3m, area 1693.5m2: historic courthouse merged with 2013 expansion, too-big/merged; historic block modelled in south portion, expansion mass as plain rear block.
Anchor = footprint ring vertex-mean (-84.03290833170732, 35.087055702439024), never the NRHP point [-84.03285801599998, 35.08679957600003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.9x70.7 m frame (u at -58.4 deg), roof/massing per evidence.
2. Openings/features: bay rhythm, doors/windows per evidence; unseen elevations follow documented rhythm.
3. Refinement: porch/tower/cupola/chimneys/cornice as documented; ornament simplified.

Eave 9.0m two stories, cupola top 26.0m inferred (nomination: cupola rises full two stories above roof); Overture height 7.93m is expansion/eave scale, not cupola. Gaps/inference flagged above. Mapillary not used.

## Judge reviews

# Independent judge review — cherokee/79001692

Judge: NC independent judge J4 (did not sculpt this model). Local only; no GitHub.
Method: read SKILL.md judge loop and NC BRIEF judge section, README.md and sculpt.py, rendered candidate.gltf and rounds/stage-1.gltf with pipeline/render_gltf_png.py, and compared against the evidence stated in the README (real NPS text+photos only for hyde/77000110, viewed in cache-ncF; others text-only/substitute extracts, no nomination photos). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2.5/2.5/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Merged 1,693.5 m2 footprint lets the plain 2013 expansion dominate as a ~53 m hip-roofed rear block, dwarfing the historic courthouse; the documented five-bay diagonal entrance pavilion is absent and the front is flat.
footprintProblem: too-big

## Critique

Evidence: NPS PDFs placeholders; NC HPO thematic extract plus web, no photos. Correctly rejects the named museum/library footprint and chooses the named courthouse footprint, and includes tetrastyle portico, tan cornice, blue-gray marble palette and monumental two-story cupola with lantern. But proportions are wrong in render: historic block is compressed at one end, expansion mass/roof overwhelm it, side windows are placed on full-footprint segments so they fall along the expansion, and cupola is stacked smooth cylinders without balustrade/urns or louvered round-arch openings. Corinthian detail is necessarily simplified, but diagonal pavilion is a defining feature, not ornament.

## Regression and detail check

Regression/detail: stage-1 already had the expansion-dominated massing, so later portico/cupola do not regress it, but they cannot rescue proportion. Windows are regular; silhouette cupola/lantern present, no statue/spire confusion. Detail missing: balustrade, urns, louvered arches, diagonal pavilion.

Independence: J4 did not sculpt this building and made no sculpt.py edits; this JUDGE.md is the only file written for this ref.
