---
nrhp_ref: '87001357'
name: Walthourville Presbyterian Church
state: georgia
county: long
city: Walthourville
address: Allenhurst Antioch Rd.
gers_id: 8f4c88fb-cf0b-45df-9c87-c9ab4098fe17
overture_version: 2
status: held
held_reason: identity unsure-match, score 37.8 margin 9.7 over neighbour; geometry
  PASS but identity thin
lon: -81.61388315
lat: 31.75010137
eave_height_m: 5.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001357
sculpt: sculpt.py
anchor:
  lon: -81.61388315
  lat: 31.75010137
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000819719364a6754c088f7771101c03f40bdb89e32486754c0cdd3145c07c03f40e0d00083496754c09566f3380cc03f40a4af7b864b6754c0270ba9ec05c03f40819719364a6754c088f7771101c03f40
  bbox:
  - -81.6139847
  - 31.7500163
  - -81.6137816
  - 31.7501865
publishable: false
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: identity unsure-match, score 37.8 margin 9.7 over neighbour; geometry
    PASS but identity thin
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001357 — Walthourville Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Vernacular Gothic Revival frame church, white weatherboard, rectangular, NE entrance front dominated by attached three-stage belfry/steeple forming entrance portico, front-gabled roof slightly lower than steeple peak, square-headed main double entrance, all other openings lancet-arched with louvered shutters, 4 lancet windows each side, small rear projection/secondary entrance, steeply pitched four-sided steeple. Photo 1 viewed.

## Match decision

Chosen GERS `8f4c88fb-cf0b-45df-9c87-c9ab4098fe17` v2, score 37.8, dist 2.2 m,
area 176.0 m², margin 9.7 over next candidate, evidence ['dist 2.2m'],
candidate name None. Anchor = footprint ring vertex-mean (-81.61388315, 31.75010137),
never the NRHP point [-81.61389561399994, 31.75018741100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.1×15.8 m frame (u at -47.6°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): opened belfry lower stage as entrance portico (side walls, front columns, double door visible through, steps at portico face), added small rear projection with secondary door and upper-stage tower side lancets. Note text/photo tension on roof-vs-steeple height retained from stage-3. Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 5.6 m / total 13.2 m. Gaps/inference: Score 37.8 margin 9.7 - identity held in report; front assumed +v short end; steeple height from Photo 1 proportion.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 87001357 Walthourville Presbyterian Church (long County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Section 7 + Photo 1 viewed; render viewed. Match score 37.8, margin 9.7, dist 2.2 m - identity held.
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Main double entrance is hidden behind the solid belfry block instead of opening through its portico; rear projection missing.
footprintProblem: unsure-match

## Critique

Massing/roof: rectangular frame church, front-gabled roof and attached three-stage belfry/steeple are right in kind; roof peak vs steeple proportion follows Photo 1 more than the text ('only slightly lower'), a text/photo tension the model does not note. Openings/bays: four lancet windows per side and front lancets are correct counts; louvered shutters are absent, tower lancets are front-only (upper stage also has side openings), and the square-headed double door is placed on the church front wall behind the solid tower block. Features: belfry stage bands, steep four-sided steeple and finial are present; the belfry-as-entrance-portico (open, with steps/platform) and the small rear projection/secondary entrance are not - rear door/window sit on a flat wall. Materials/color: white weatherboard spec and dark roof match Photo 1. Footprint fit: rectangular 176 m2 footprint at 2.2 m with low score/margin; tower projects beyond the rectangle, so identity and fit remain unsure.

## Regression / detail check

Regression/detail: stages present, candidate = stage-3. Lancet regularity is good; silhouette (steeple vs roof) is plausible from the photo. Fix first: open the belfry portico with the double door on its face, add rear projection and tower side lancets; confirm identity before treating footprint as settled.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Identity is not publishable yet: match score 37.8, margin 9.7 (unsure-match); louvered shutters missing and roof-vs-steeple height follows Photo 1 over text ('only slightly lower').
footprintProblem: unsure-match
leaveOffMap: identity unsure-match (score 37.8, margin 9.7) - do not publish until match confirmed

Critique: Belfry lower stage is now an open entrance portico (side walls, front columns, double door visible through, steps), rear projection/secondary door and upper-stage side lancets added. Four lancets per side, front lancets, three-stage belfry, steep four-sided steeple/finial and white weatherboard match Photo 1.

Regression/detail check: Regression vs stage-3: hidden entrance and missing rear projection fixed, no unsupported complexity. Lancet regularity correct; steeple (not spire/statue) silhouette correct, shutters absent.
