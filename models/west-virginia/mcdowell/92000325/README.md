---
nrhp_ref: '92000325'
name: Page Coal and Coke Company Store
state: west-virginia
county: mcdowell
city: Pageton
address: WV 161
gers_id: fd53caae-8363-43a5-a070-97da1dd0681d
overture_version: 4
status: finished
held_reason: null
lon: -81.46459519999999
lat: 37.349394249999996
eave_height_m: 9.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000325
anchor:
  lon: -81.46459519999999
  lat: 37.349394249999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000009932cbf9bd5d54c08e345df4baac424015095c0dbf5d54c07db5fef1b9ac424076487bcdbc5d54c0c2bc6ce0b3ac42405f82aed8ba5d54c0c11259b5b5ac42408e79782abb5d54c0a9e4f791b6ac4240122d1e83ba5d54c061d6d52eb7ac42405f82aed8ba5d54c043a38515b8ac424065147074ba5d54c060747973b8ac42405f402fdcb95d54c0ea0198d7b6ac424095568d6fb95d54c0d84eef3db7ac4240413855adbb5d54c0810aa249bdac42402e8210dabc5d54c0bd569d30bcac4240fe59982abd5d54c0522ae109bdac4240eca35357be5d54c0f9b605f0bbac42409932cbf9bd5d54c08e345df4baac4240
  bbox:
  - -81.4647859
  - 37.3492394
  - -81.4644431
  - 37.3495266
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000325 — Page Coal and Coke Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, held pending re-judge).
Render in `render.png`.
Stage 5 fix round (McDowell HELD, JUDGE.md fixes, cache-wv7 evidence re-checked): East side keeps its eight documented upper bays but the invented eight-bay ground floor is removed (alternate sash plus one secondary entrance); delivery entrance modelled in the west facade with its concrete surface to the rear, and the two-story rear wing sits on the rear elevation with its service entrance; tall stone foundation distinguished from the concrete platform; concrete parapet continued around three sides over the tall brick cornice and entablature. Parapet inscription lettering not modelled. `rounds/stage-5.gltf` = `candidate.gltf`, pending independent re-judge; fixer did not judge.

## Evidence

1914 A.B. Mahood two-story brick company store on tall stone foundation, broad concrete platform front and east side with end steps, center door flanked by display windows (altered), five bays double-hung windows facade and west second story, eight bays east side, tall brick cornice with concrete parapet inscribed with company name, bold concrete entablature front and side corners, two-story rear brick wing, delivery entrance west/rear. Section 7 + Photos viewed (parapet store, platform).


## Match decision

Top candidate score 34.9, dist 5.1 m, 510.2 m2; size/plan converge, footprint includes platform/rear wing. Accepted, flagged partial/merged.
Anchor = footprint ring vertex-mean (-81.46459519999999, 37.349394249999996),
never the NRHP point [-81.46454359199998, 37.349237526000024]. Footprint 510.2 m2,
dist 5.1 m, score 34.9, sources ['Microsoft ML Buildings'],
name None. Footprint problem: partial/merged: platform and rear wing in footprint.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.0 m, total 10.0 m. Eave 9.0 m / total 10.0 m parapet from two stories on tall foundation + photo; Overture height 6.45 m not used as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Stage-5 fix applied per JUDGE.md; held pending independent re-judge. Fixer did not judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# JUDGE — 92000325 Page Coal and Coke Company Store

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photos in cache-wv7 (1914 A.B. Mahood two-story brick store on tall stone foundation, broad concrete platform front and east side with end steps, likely center door flanked by display windows, five bays double-hung facade and west second story, eight bays east side, tall brick cornice with concrete parapet inscribed with company name, bold concrete entablature front and side corners, two-story rear brick wing, delivery entrance); README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two-story flat-parapet block on a platform with rear wing and raised facade parapet reads correctly; rear wing placement is approximate. |
| Openings/bays | 3.5 | Five facade upper bays, display windows and center door, and eight east bays present; eight east ground-floor windows and the delivery entrance are undocumented/absent. |
| Features | 3.5 | Entablature band, parapet name panel, corner blocks, platform and end steps present; inscription blank and tall stone foundation reads as concrete trim. |
| Materials/color | 3.5 | Brick with concrete parapet/entablature/platform is the right palette; stone foundation not distinguished. |
| Footprint fit | 3.0 | Score 34.9 at 5.1 m, 510.2 m2 including platform and rear wing; identity by size/plan convergence, footprint larger than the modelled block. |

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Footprint/platform/rear-wing relationship is only approximate, and the east ground floor invents a full eight-bay rhythm the nomination does not document.
footprintProblem: too-big

Specific fix instructions:
- Verify east ground-floor openings and delivery entrance against photos; remove invented bays that cannot be evidenced.
- Distinguish tall stone foundation from concrete platform and place the two-story rear wing on the rear elevation.
- Keep parapet/entablature; record inscription lettering as not modelled if the panel stays blank.
- Regression/detail pass: five/eight-bay rhythms regular, flat-parapet silhouette correct, no spire/statue-type error; no prior judged round.

## Independent re-judge (stage 5)

Independent re-judge (did not sculpt/fix). Stage-5 candidate/render/README/sculpt.py inspected against prior JUDGE.md evidence and fix instructions; geometry not edited. Triangular shards are a painter's-algorithm render artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two-storey flat-parapet block, platform, rear wing on rear elevation and raised parapet read correctly. |
| Openings/bays | 4.0 | Five facade bays, eight east upper bays without invented ground rhythm, delivery entrance and display/centre door present. |
| Features | 3.5 | Entablature, three-side concrete parapet over brick cornice, platform/steps present; inscription blank. |
| Materials/color | 3.5 | Brick/concrete palette with tall stone foundation distinguished from platform. |
| Footprint fit | 3.0 | 510.2 m2 including platform/rear wing; identity by convergence, footprint larger than block. |

Final scores: 3.5/4.0/3.5/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Footprint/platform relationship approximate and parapet inscription not modelled.
footprintProblem: too-big

Specific fix instructions:
- No required fix for pass; optional refinement of largest discrepancy above.
- Regression/detail pass: documented rhythm/silhouette checked against prior round; no new spire/statue-type error introduced.
