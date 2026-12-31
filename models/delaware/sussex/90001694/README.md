---
nrhp_ref: '90001694'
name: Hearn Potato House
state: delaware
county: sussex
city: Laurel
address: .6 mi. N of jct. of DE 74 and DE 62
gers_id: 39ee55fd-b730-47f7-be94-330e6f8b1d33
overture_version: 1
status: finished
lon: -75.4595979
lat: 38.585656775000004
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001694.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001694.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001694
anchor:
  lon: -75.4595979
  lat: 38.585656775000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e80a009f69dd52c010560850f84a4340460d011b6bdd52c05e83bef4f64a4340cfdc9e7b6add52c005589a4af54a434071da9dff68dd52c0236b0da5f64a4340e80a009f69dd52c010560850f84a4340
  bbox:
  - -75.4596622
  - 38.5856107
  - -75.4595336
  - 38.5857029
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 52295190-afce-4a8a-83b8-0cff298aad33
  judge_agent: cd9aa44a-f7da-46f0-830a-2b9b51e9172a
  fix_agent: 53930a0e-a005-4d96-916d-1d2690e7c1e4
  rejudge_agent: c329b9f8-1707-4559-b1fc-d6fe0a06b5ca
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001694 — Hearn Potato House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos p.1 viewed. 'one and one half story, gable fronted, balloon frame structure resting on a brick foundation and built circa 1900...measures 18 feet 3 inches by 28 feet 3 inches...Fenestration is original, and consists of first floor loading door on the front elevation and second floor loading doors on front and rear gable elevations. Doors retain their interior sliding, and exterior hinged doors. Braces for a second floor loading platform may still be seen on the front elevation. North lateral side...centered, second floor loading door, above a six over six light window. South lateral side has extensive fenestration including center hinged loading doors on first and second floor levels each flanked by six over six light windows...exterior vertical weatherboards...roof is of original wood shingles...interior brick chimney...in the southeast corner...approximately three feet from the front gable wall.' Photo: dark vertical-board walls, steep wood-shingle gable, small chimney near front ridge.

## Match decision

Top candidate chosen: score 50.8, dist 14.2 m, area 59.1 m2, exact name 'Hearn Potato House', agricultural/farm_auxiliary, 9.1x6.5 m rectangle vs documented 8.61x5.56 m (47.9 m2) - footprint somewhat wide, likely eave/ML dilation. Identity confident by exact name + size. Front gable end (SW, u=-4.6) inferred; farm complex buildings not modelled.
Chosen GERS 39ee55fd-b730-47f7-be94-330e6f8b1d33 v1, score 50.8, dist 14.2 m,
area 59.1 m2, Overture height None, sources ['OpenStreetMap'],
name 'Hearn Potato House', evidence ['dist 14.2m', "name-sim 1.00 'Hearn Potato House'"].
NRHP point [-75.45937123799996, 38.58566994200004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.4595979, 38.585656775000004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands and
   documented features; lettering not modelled.

Heights: eave 3.5 m, total 6.4 m. Eave 3.5 m / ridge 6.4 m from 1.5-story steep gable in Photo p.1 and 18'3 width; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring/comments. Status held pending
independent judge.

Stage-5 fix (2026-12-30): block rebuilt to documented 18'3"x28'3" (5.56x8.61 m, centred on anchor; footprint 9.2x6.6 m was dilation) and eave raised 3.5->3.9 m at same steep pitch (ridge 6.4 unchanged), so lateral second-floor loading doors are full doors (2.35-3.8, clear of eave) instead of 0.8 m slots clipped at the eave; lateral 6/6 sash regularised full-height both levels (lower 0.8-2.2, upper 2.25-3.6), front/rear gable doors and platform ledge/braces/chimney shifted to new walls/eave. Frontmatter eave_height_m (3.5) superseded by 3.9 here. Regression: silhouette steep gable unchanged, no added features. Render checked: stacked centre doors + regular sash read full-height under eave.

## Judge reviews

Final scores: 4.0/3.0/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Lateral second-floor loading doors/windows are squeezed into 0.7-0.8 m slots clipped at the eave.
footprintProblem: too-big

Scores are massing/openings/features/materials/footprint. Separate critical judge; did not sculpt. Compared README+sculpt.py, fresh render, Text Sec.7 and Photos p.1 south/southeast + north views (cache-S2E).
Justification: Steep wood-shingle gable-fronted 1.5-story block, dark weatherboard palette, front/rear gable loading doors, platform braces/ledge and small brick chimney near the front ridge match text and photos well. Deductions: footprint/model 9.2x6.6 m is materially wider than the documented 18'3\"x28'3\" (5.56x8.61 m); south lateral fenestration is denser than the near-blank photographed side; and the lateral upper loading doors and 6/6 windows are compressed against the eave so they read as clipped slots in the render rather than full doors/sash. Clapboard texture stands in for vertical weatherboards.
Identity: confident — exact Overture name 'Hearn Potato House', agricultural use and size convergence despite 14.2 m point distance.

## Re-judge (stage-5, separate judge, did not sculpt/fix)
Re-judge scores: 4.0/3.5/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Model now sits inset within the dilated outline and south lateral fenestration is denser than the near-blank photographed side; clapboard texture stands in for vertical weatherboards.
footprintProblem: too-big

Justification: Stage-5 fix verified in fresh render + sculpt.py (candidate = stage-5.gltf): block rebuilt to documented 18'3"x28'3" (5.56x8.61 m) centred on anchor, eave raised to 3.9 m at unchanged steep pitch/6.4 m ridge, so lateral upper loading doors are full-height (2.35-3.8 m, clear of eave) and 6/6 sash are regular full-height both levels — the clipped-slot defect is gone. Steep wood-shingle gable, dark weatherboard palette, front/rear gable loading doors, platform ledge/braces and small chimney near front ridge match Text Sec.7 and Photos p.1. Regression check: silhouette, chimney and platform unchanged in character; no added/invented features, no regularity errors introduced. Footprint outline itself remains ML/eave-dilated (too-big) but the modelled building is now documented size and correctly rooted/oriented within it, hence footprint fit 3.5. Identity: confident — exact Overture name 'Hearn Potato House'.
