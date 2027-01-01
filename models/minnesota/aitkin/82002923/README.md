---
nrhp_ref: '82002923'
name: Aitkin County Courthouse and Jail
state: minnesota
county: aitkin
city: Aitkin
address: 209 and 217 2nd St., NW
gers_id: 9afa9ecb-3c98-4770-92fe-d80c663fa0c9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.71051521
lat: 46.53279137
eave_height_m: 9.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002923
sculpt: sculpt.py
anchor:
  lon: -93.71051521
  lat: 46.53279137
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000958be722746d57c0a6cfb3fe3b444740feea1626786d57c02f579aef3b4447404bcd7921786d57c04e90227c394447400f536c16796d57c0fa91c77839444740fd6b79e57a6d57c05495117239444740921447d47a6d57c02dcce7813444474073c7516f7c6d57c09e11007734444740c0a9b46a7c6d57c099d0c9f7314447409532045b806d57c0b71787e9314447409b37f350806d57c078b06ab52c444740bab596137e6d57c0b46cf7bc2c444740d1f7640f7e6d57c073cb587e2a44474090c657f17c6d57c05b898a822a4447403dc8fced7c6d57c0bb97fbe428444740c35f387c776d57c0a4552de9284447407033cb54776d57c08bb102322a4447402326f26e766d57c091e4034c2a4447409ae326b4766d57c0517af02433444740238216b7766d57c05074b8b1344447402cfb09c2706d57c0325b0de4344447409d572bc9706d57c054539275384447400eb44cd0706d57c05e09490b3c444740958be722746d57c0a6cfb3fe3b444740
  bbox:
  - -93.7109592
  - 46.532498
  - -93.7100072
  - 46.5330824
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002923 — Aitkin County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Courthouse 1929 Beaux-Arts: 2-storey flat roof/parapet, light brick + Bedford stone, slightly projecting 3-bay centre flanked by single bays, stone raised foundation, paired engaged pilasters, inscription stone 'Aitkin County' on parapet, symmetrical multi-pane windows in recessed panels, upper shorter, hoods/consoles over 3 central 1st-floor openings. Jail 1915 west: 2-storey red-brick hip-roof sheriff residence + rear cell block, columned portico/transom/sidelights, quoined corners, entablature, stone sills/lintels/keystones, 6/1 windows, segmental dormers. Photos viewed (both).

## Match decision

chosen candidate idx0 score 111.1 dist 0.0m area 2513.2m2 margin_vs_other 78.2 sources OpenStreetMap,Microsoft ML Buildings name=Aitkin County Courthouse; footprint 72.9x64.6m at 0deg. Anchor = footprint ring vertex-mean (-93.71051521, 46.53279137), never the NRHP point [-93.71053311699995, 46.53298465200004].
Identity: merged footprint: one polygon covers courthouse+jail+later links/additions (2513m2); internal division approximate, identity_held, awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 72.9×64.6 m on footprint axes (u at 0°, centre offset 2.45,-0.13), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 9.5 m / total 11.0 m from nomination form and photo proportion.
Palette wall [0.72, 0.62, 0.5, 1] roof [0.35, 0.33, 0.32, 1] accent [0.82, 0.78, 0.68, 1] texture brick.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 82002923 (mn17j, independent judge, not sculptor)

Scores: 2.5/3/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: courthouse, jail and cell block are three disconnected boxes with a ~10m gap and no links, inside a merged 2,513m2 footprint; model volumes total ~1,700m2 and do not fill or divide the polygon credibly
footprintProblem: wrong-shape

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Courthouse: flat roof/parapet, light brick, raised stone foundation band, inscription stone, pilaster columns and symmetrical tall windows on the front are present, but there are no side/rear windows, no recessed panels/hoods/consoles, and the 3-bay centre does not project. Jail: hip roof and columned portico slab present, but it is the same light brick as the courthouse (documented red brick), quoined corners/entablature/keystones absent, windows front-only. Cell block is a third detached hip box. Identity of the complex is certain (named, score 111.1); internal division is the failure.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
