---
nrhp_ref: '80001324'
name: Emmett Presbyterian Church
state: idaho
county: gem
city: Emmett
address: 2nd St. at Wardwell Ave.
gers_id: 82ea863f-f4e2-40ec-bd61-2bae1dec514e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.497817778
lat: 43.872882778
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001324
sculpt: sculpt.py
anchor:
  lon: -116.497817778
  lat: 43.872882778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000a208a9dbd91f5dc085984baab6ef454038ba4a77d71f5dc0791edc9db5ef4540e0a293a5d61f5dc0f4a3e194b9ef454078279f1edb1f5dc0f92ccf83bbef454078279f1edb1f5dc097546d37c1ef45402ff99ffcdd1f5dc097546d37c1ef45402ff99ffcdd1f5dc05f268a90baef45404b766c04e21f5dc05f268a90baef45404b766c04e21f5dc085984baab6ef4540a208a9dbd91f5dc085984baab6ef4540
  bbox:
  - -116.49817
  - 43.87273
  - -116.497476
  - 43.873084
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001324 — Emmett Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged footprint with later additions, historic portion approximated. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1909 red-brick church on concrete foundation, basically rectangular, low bungaloid massing, flared-eave low-shouldered roof hipped to rear and jerkin-headed over clapboard front gable, outset entry tower at left front with steep flared pyramidal cap, pointed-arch entry with tripartite light and brick label molding, triple gothic-arched windows in shallow gabled cross-bays, segmental-arched smaller openings/belfry lights. Photo 1 view from north (tower left, clapboard jerkin gable, brick lower) and east view viewed.

## Match decision

Chosen 82ea863f point-in-footprint (true dist 0.0m recomputed), area 1054.6m2 - merged historic church + later church additions east/north; no other candidate within 31m. Historic 1909 block modelled in south-west portion, additions lower/plain to north-east, flagged merged. Original match score/distM not trusted (offset bug).
Chosen GERS `82ea863f-f4e2-40ec-bd61-2bae1dec514e` v2, true dist 0.0 m, area 1054.6 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.497817778, 43.872882778), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 55.7×39.1 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 4.6 m / total 7.4 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.52, 0.25, 0.18, 1], roof [0.3, 0.28, 0.27, 1], accent [0.88, 0.85, 0.78, 1], texture brick.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): 1909 church rescaled to ~15x11 m (photo proportion, no stated dims) inset SW in 1054.6 m2 merged footprint, additions suppressed low/plain; square entry tower with steep flared two-tier pyramidal cap (total height now 8.8 m), jerkin-headed clapboard front gable, triple-gothic cross-bays. Merged-footprint cap remains. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): additions demoted further (lower, thin single-plane shed caps, sparse openings); cross-bays prouder with taller triple-gothic plain sash; jerkin gable eave line, thinner roof overhangs. Merged-footprint cap (2) remains. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 80001324 Emmett Presbyterian Church (gem, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 2/3/2/4/2 = 2.6
Verdict: HELD
Largest discrepancy: Historic church is swallowed by the 1054.6 m2 merged footprint (point-in, 0.0 m); entry tower/pyramidal cap and jerkin-headed clapboard gable barely read
footprintProblem: merged-footprint

Photo: low red-brick bungaloid church, outset left tower with steep flared pyramid, triple gothic cross-bay windows. Model is a sprawling low hip-roof complex; tower is flattened at this scale and additions dominate. Fix: model 1909 block at true scale, raise tower/cap, suppress additions.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: 1909 block rescaled and flared pyramidal tower cap now reads (improvement vs stage-3 sprawl), but historic church remains a small SW fragment against vast flat addition slabs; jerkin-headed clapboard gable and triple-gothic cross-bays barely read
footprintProblem: merged-footprint — 1054.6 m2 point-in outline merges church+later additions; historic extent not outline-verified, capped at 2

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: flared pyramidal tower cap and prouder triple-gothic cross-bays read with no regression, but 1909 church remains a small SW fragment against vast flat addition slabs (one gap reads detached) and jerkin clapboard gable is weak
footprintProblem: merged-footprint — 1054.6 m2 point-in outline merges church+later additions; historic extent not outline-verified, capped at 2
