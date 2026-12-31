---
nrhp_ref: '96001590'
name: Sensenig, Emerson and Lucretia, House
state: idaho
county: ada
city: Boise
address: 1519 W. Jefferson St.
gers_id: 7d360348-810c-4e56-8869-fc9637030cca
overture_version: 2
status: held
held_reason: held pending review
lon: -116.21070625
lat: 43.622375250000005
eave_height_m: 6.3
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001590
sculpt: sculpt.py
anchor:
  lon: -116.21070625
  lat: 43.622375250000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007959130b7c0d5dc034bdc458a6cf4540626534f2790d5dc06d1ff296abcf45409d2ff65e7c0d5dc0e31b0a9fadcf45409ce1067c7e0d5dc07a354069a8cf45407959130b7c0d5dc034bdc458a6cf4540
  bbox:
  - -116.210845
  - 43.622264
  - -116.210568
  - 43.622486
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001590 — Sensenig, Emerson and Lucretia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical, hash-verified).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story rectangular house approx 50x30 ft, shallow hipped roof, brick first story, shingled second, wrap porch north+west on round columns over brick balustrade, hipped dormers north+west, two corbelled brick chimneys, two-story rear (south) el with enclosed/sleeping porches, Palladian-like north window, three-sided west bay. Photos: north, west, south/rear views.
Quoted: "two-story rectangular structure with a shallow pitch hipped roof. Its dimensions are approximately 50' x 30'" / "first story is composed of brick masonry" / "second story is of balloon-frame construction consisting of square-cut coursed wood shingles" / "wrap-around porch covers the first story's north and west facades" / "two-story rear el".

## Match decision

Corner-lot outline at Jefferson/16th verified against Mapillary pano (see README); 282 m2 outline overstates documented main block, so documented size inset on demoted plinth. Neighbouring 137 m2 outline SE and named Bush Apartments rejected as adjacent buildings.
Chosen GERS 7d360348-810c-4e56-8869-fc9637030cca v2 score 30.3 dist 9.7 m, area 282 m2.
Anchor = footprint ring vertex-mean (-116.21070625, 43.622375250000005), never the NRHP point [-116.21045052899996, 43.62244364400004].
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -30 deg from east);
   documented size inset with demoted 0.35 m plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], pale frames, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/steps, dormers as documented;
   lettering not modelled. Two-tone split kept where documented materials change.

Heights eave 6.3 m / total 9.2 m. Eave 6.3 m / total 9.2 m (chimney) from two-story form and photo proportion; no documented height.
Wall [0.55, 0.32, 0.24, 1], roof [0.48, 0.42, 0.36, 1], accent [0.10, 0.14, 0.18, 1], texture brick;
wall baseColorFactor left white/absent so the texture carries the colour.
Gaps: Outline (282 m2, 13.8x20.4 m in frame) overstates the documented main block; main block inset to 30 ft depth with porch/el inside the outline and the remainder demoted to a 0.35 m ground-tone plinth. Exact el/porch dimensions not documented; heights from photo proportion. Mapillary used only to verify corner-lot identity: panorama 1561497018954313 by marker_geo1, CC BY-SA 4.0, viewed locally in cache, not redistributed. Extant in that imagery and in Overture 2026-12-16.0.

## Judge reviews

# Judge — 96001590 Sensenig, Emerson and Lucretia, House (stage-3)
Scores: M4/O3.5/F3.5/Mat3/FP2.5 = 3.30
Verdict: HELD
Largest discrepancy: too-big footprint: documented house inset on a demoted plinth slab extending well beyond the porch/el, so the outline (282 m2) still dominates the model; second story and roof also merge into one grey-brown tone and the hipped dormers are token-sized.
footprintProblem: too-big
Evidence
- Candidate byte-identical to rounds/stage-3.gltf (sha256 dfa1586ceed0, 4,749 tris); z-buffered texture-aware front/back/left/right/plan/iso renders viewed.
- NPS Section 7 + Photos: two-story 50x30 ft, shallow hipped roof, brick first story, shingled second, wrap porch north+west on round columns over brick balustrade, hipped dormers north+west, two corbelled chimneys, two-story rear el with sleeping-porch ribbon, Palladian-like north window, three-sided west bay — all present in render, porch open (not solid), Palladian centre-north, el ribbon visible.
- Match: corner-lot outline at Jefferson/16th; identity verified in Mapillary panorama 1561497018954313 by marker_geo1, CC BY-SA 4.0 (viewed in cache, not redistributed) — hipped wrap-porch house on the corner, brick neighbour across street rejected. Outline overstates main block, hence too-big cap: HELD regardless of mean; FP<3 also fails PASS gate.
- Rendered colour: brick texture first story good; second-story shingles rendered as flat roof-colour grey-brown with no shingle texture, dormers small boxes at eave vs prominent photo dormers. Heights eave 6.3/total 9.2 m plausible; no sinking/floating, openings proud, no invented grid beyond tall sash rhythm.

## Re-judge (stage-5)
Final scores: M4/O4/F4/Mat3/FP3 = 3.60
Verdict: HELD
Largest discrepancy: Footprint remains too-big (282 m2 outline vs documented ~50x30 ft main block) despite the tight clipped plinth; second story is now cream and distinct from the roof but flat with no shingle texture, and the Palladian window reads as a brown panel.
footprintProblem: too-big
Evidence
- Independent re-judge, fixer self-scores ignored. Candidate byte-identical to rounds/stage-5.gltf (sha256 18b04134c577, 4,815 tris); own z-buffered texture-aware front/back/left/right/plan/iso renders viewed.
- NPS text/photos + Mapillary pano in cache (marker_geo1, CC BY-SA 4.0, viewed locally, not redistributed): corner-lot hipped wrap-porch house identity confirmed; brick first story, cream/shingled second, open porch on columns over balustrade, enlarged hipped dormers, two chimneys, rear el with sleeping-porch ribbon all present.
- Plinth now tight (bounds ~13.2x18.2 m, thin border in iso/plan), so plinth ratio no longer dominates; but too-big footprint cap applies regardless of mean, hence HELD. FP3 reflects verified identity/inset documented size.
