---
nrhp_ref: '84000710'
name: Goodwin Building
state: arizona
county: maricopa
city: Tempe
address: 512-518 S. Mill Ave.
gers_id: 1aa98bd5-2085-4cd5-ae75-1c353a64e619
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94041169
lat: 33.42494929
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000710.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000710.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000710
sculpt: sculpt.py
anchor:
  lon: -111.94041169
  lat: 33.42494929
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000ff59f3e32ffc5bc0a2cf471971b64040700f9df930fc5bc002d8800871b64040b1b90fe530fc5bc0e9ceb81567b64040dce2d0112ffc5bc07889a02067b64040e803b80f2ffc5bc04f9a61fe65b64040cf705ef731fc5bc019e3c3ec65b640401c53c1f231fc5bc097aebbd463b640402fde8fdb2ffc5bc0bb287ae063b64040f32103d42ffc5bc046329a4b60b64040599187742efc5bc016aefd5360b64040d0f297712efc5bc0f36789df5eb64040b12c3d3f31fc5bc0e72f99cf5eb64040ab10453731fc5bc025e428e55ab6404022cbdd4232fc5bc013a749df5ab640409310f63732fc5bc093228d6555b64040c6504eb42bfc5bc02810768a55b64040d8bb3fde2bfc5bc082870e266ab640403606f8c92cfc5bc0ca4d79196ab6404071a2a7122ffc5bc02956b2086ab64040d0d8f2252ffc5bc0318a2f2471b64040ff59f3e32ffc5bc0a2cf471971b64040
  bbox:
  - -111.9405677
  - 33.4244811
  - -111.9401675
  - 33.4253278
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000710 — Goodwin Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS inventory Section 7 + Photos 1 viewed (antique storefronts). One-story rectangular four-bay brick commercial cast-iron storefront supports, original 72x80ft two 25ft bays + 12ft bay to IOOF south, 12x40ft bay added north 1912, small brick warehouse NW 1919 + rear concrete-block/frame additions, south half original massing/detailing storefronts modified, north half stuccoed over.

## Match decision

Chosen GERS `1aa98bd5-2085-4cd5-ae75-1c353a64e619` v1, score 37.8, dist 2.2 m,
area 2289.1 m², sources OpenStreetMap, USGS Lidar.
Score37.8 dist2.2 but 2289m2 merged whole-block footprint; modelled documented 25.6m frontage x 24.4m depth shrunk within merged footprint, identity_held, merged shrink flagged.
Anchor = footprint ring vertex-mean (-111.94041169, 33.42494929), never the NRHP point
(-111.94014880399999, 33.424811119000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -14.9..23.1,
   v -52.2..42.2 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: four-bay division restored (12 ft + 25 ft + 25 ft + 12 ft north bay, piers/pilasters at divisions, storefronts grouped per bay); stuccoed-over north half in trim stucco on front and north side vs brick south half; invented side/rear windows and chimney removed; cast-iron piers in roof material; roof in roof material. Merged-footprint cap unchanged.

Palette WALL [0.56, 0.33, 0.25, 1] / ROOF [0.55, 0.48, 0.42, 1] / ACCENT dark glass [0.14, 0.16, 0.18, 1], TEXTURE brick,
from documented materials above. Heights eave 4.6 m / total 5.6 m:
Eave 4.6/total 5.6m one-story commercial + parapet; Overture h13.3 is merged block, not used. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 84000710 Goodwin Building

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3.5/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: documented 25.6 m frontage x 24.4 m depth modelled shrunk within a 2289 m2 merged whole-block footprint; stuccoed-over north half and four-bay division are not differentiated
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
One-story brick commercial block with east storefront panels, cast-iron piers ground-to-cornice, storefront cornice/sign band, parapet coping and NW warehouse hint matches the antique-storefront photo in massing. Invented regular windows on side/rear elevations and a chimney weaken it. Merged footprint caps fit at 2 despite score 37.8 at 2.2 m.

## Regression / detail check
Regression/detail: storefront panel rhythm regular (<=1.6 m panels), piers seated; sign lettering absent, no spurious tower/spire.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/4/3.5/3.5/2 = 3.30
Verdict: HELD
Largest discrepancy: documented 25.6 m frontage x 24.4 m depth modelled shrunk within 2289 m2 merged whole-block footprint caps footprint fit
footprintProblem: merged
Critique: Four-bay division restored (12+25+25+12 ft, piers/pilasters at divisions, storefronts grouped per bay), stuccoed-over north half differentiated in trim stucco vs brick south half, invented side/rear windows and chimney removed, cast-iron piers in roof material. One-story commercial massing matches storefront photo; modelled height 4.9 m vs README total 5.6 m noted. Merged identity caps footprint at 2.
Regression/detail check: vs stage-3: invented openings/chimney removed, storefront panel rhythm regular, piers seated; sign lettering absent, no spurious tower.
