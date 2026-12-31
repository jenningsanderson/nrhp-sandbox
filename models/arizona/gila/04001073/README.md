---
nrhp_ref: '04001073'
name: Ox Bow Inn
state: arizona
county: gila
city: Payson
address: 607 W. Main St.
gers_id: 691646de-386c-41c8-bfaa-2d7c6674b634
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: merged hotel+garage complex footprint'
lon: -111.33701076
lat: 34.23085699
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001073
sculpt: sculpt.py
anchor:
  lon: -111.33701076
  lat: 34.23085699
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a0000004137ead78cd55bc06215ca1d911d41400b0a83328dd55bc0b597231a931d41409dc8827893d55bc02c103d29931d4140fce7c47993d55bc02ccebd2c921d4140dd6921b795d55bc0a94bc631921d4140efa600bd95d55bc02ab39cdf8b1d4140c66f0a2b95d55bc00034efdd8b1d41405a2fe12b95d55bc09555229a8a1d41403d61890794d55bc0d7169e978a1d4140de41470694d55bc0777ef6c88b1d414026af29eb92d55bc065f95f538c1d4140f61384e192d55bc065f95f538c1d4140b55208e492d55bc0c63b1b4d891d41409131d2e693d55bc0847a9f4f891d41408510ebe893d55bc050e3defc861d41404d58d1d58cd55bc01a2c41eb861d41405979b8d38cd55bc0bad51819891d414062fec00b91d55bc049900024891d4140ce3eea0a91d55bc090f40e5c8a1d41409811836591d55bc04db791578c1d414080457efd90d55bc0c45dbd8a8c1d4140c206fafa90d55bc0cfd1f4238f1d414070873c388ed55bc028d53e1d8f1d4140051901158ed55bc0f33746578e1d4140ff756eda8cd55bc034f9c1548e1d41404137ead78cd55bc06215ca1d911d4140
  bbox:
  - -111.3372643
  - 34.2306799
  - -111.3367204
  - 34.2310535
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity held: merged hotel+garage complex footprint'
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001073 — Ox Bow Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

Boom Town Revival log/stone/wood inn: two-story log hotel 1984 sq ft/floor, medium-pitch gable end to street, 20-square lobby window, upstairs balcony door flanked by narrow windows, conjoined one-story garage made to appear two-story by unified false-front facade, stone base/piers, shed/gable roofs. Photos viewed.

## Match decision

Chosen GERS `691646de-386c-41c8-bfaa-2d7c6674b634` v2, score 90.0, dist 0.0 m,
area 1344.3 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Score 90 point-in-footprint, area 1344.3m2 merged hotel+garage complex; modelled as conjoined complex, flagged merged.
Anchor = footprint ring vertex-mean (-111.33701076, 34.23085699), never the NRHP point [-111.33688240499998, 34.23098816100003].
Identity flag: identity_held: merged complex footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 50.1×41.1 m block on footprint axes (u at 179.7°, front at +v), gable_v roof.
2. Openings/features: 2 floor(s), 7 front bays, 6 side bays, rect openings per Section 7/photos.
3. Refinement: falsefront, balcony, porch, chimney, sign as documented; lettering not modelled.

Heights eave 6.4 m / total 8.6 m from nomination form and photo proportion.
Palette wall [0.55, 0.42, 0.3, 1], roof [0.4, 0.38, 0.36, 1], texture wood. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Merged footprint differentiated: two-storey log hotel (gable end to street, 20-square lobby window grid, balcony door flanked by narrow windows) conjoined with one-storey garage under unified false front; stone base/piers and stone chimney; overscaled porch/sign removed, small false-front sign only. Rear merged area left unmodelled. Regression: garage/hotel bays separated, no generic regular fenestration across whole footprint.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 04001073 Ox Bow Inn

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: Merged 50.1x41.1 m footprint modelled as one huge gabled block, so two-storey log hotel, conjoined one-storey garage and unified false front are not differentiated; stone chimney/piers and 20-square lobby window/balcony door composition are lost.
footprintProblem: merged

## Critique
- Massing/roof 2/5, openings/bays 2/5, features 2/5, materials/color 3/5, footprint fit 2/5.
- Merged 50.1x41.1 m footprint modelled as one huge gabled block, so two-storey log hotel, conjoined one-storey garage and unified false front are not differentiated; stone chimney/piers and 20-square lobby window/balcony door composition are lost.

## Regression / detail check
False-front/balcony/sign are generic and overscaled across the merged block; regular windows do not match hotel/garage bays. Chimney is token, signage lettering absent. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Hotel and garage are differentiated under a false front, but log/stone construction, stone chimney/piers and the 20-square lobby/balcony composition remain weak, and the merged footprint rear is omitted.
footprintProblem: merged
Regression: huge single gabled block and overscaled porch/sign removed; bays separated without generic fenestration across the merged footprint.
