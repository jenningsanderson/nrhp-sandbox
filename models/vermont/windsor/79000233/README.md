---
nrhp_ref: '79000233'
name: Simons' Inn
state: vermont
county: Windsor
city: Andover
address: SW of Andover on VT 11
gers_id: 955d3a22-f44e-49c1-afa1-79286a9f8aea
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Three-story porch
  now has rails/balusters, arched top tier, chamfered posts and name band, ell re-materialled wood, no
  regression; still held: inn remains a stretched long brick bar vs documented c.40x36ft, porch decks
  are blue-grey slabs and name band is blank.'
lon: -72.716610958
lat: 43.25795279
eave_height_m: 7.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000233
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Three-story porch
    now has rails/balusters, arched top tier, chamfered posts and name band, ell re-materialled wood,
    no regression; still held: inn remains a stretched long brick bar vs documented c.40x36ft, porch decks
    are blue-grey slabs and name band is blank.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 3
  - 3
  - 2
footprint_problem: footprint merges inn+ell+porch; porch modelled projecting, flagged
sculpt: sculpt.py
anchor:
  lon: -72.716610958
  lat: 43.25795279
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000020000003300000006c2a96add2d52c015a0b7c205a145406bfa473ade2d52c0568f45e405a145404192a34ade2d52c015cec9e605a145406bfa473ade2d52c038769a1606a1454005bf0d31de2d52c06828493206a14540d01e7931de2d52c0a3f8421207a14540d01e7931de2d52c06237c71407a14540b2a9a91bde2d52c06237c71407a14540caeb7717de2d52c06237c71407a14540944be317de2d52c0de3e068607a145407d09151cde2d52c0323d618907a145406bfa473ade2d52c04fb2309f07a14540d6517a4bde2d52c008ecc5ab07a145404cde0033df2d52c0675023e307a1454046bcd0b7e02d52c0f061404008a145402ed62604e12d52c02de285be05a14540cfea2e9adf2d52c0459a1d4e05a1454046915acddf2d52c04b8b9f6b04a145407c4b9418df2d52c08df0f62004a14540edbebe31df2d52c06a34b91803a14540593332c8dd2d52c0ab9910ce02a145407d96e7c1dd2d52c0ab9910ce02a1454023c1afecdd2d52c0e1e01cbf01a1454018eeb7d1db2d52c03bfe0b0401a145404e603aaddb2d52c082c476f700a145409cfd8172db2d52c08ece54e300a14540429e1331db2d52c0dc99aecc00a14540cbf7e7fdda2d52c0a6e210bb00a145403d3d00f3da2d52c05340daff00a145407efe7bf0da2d52c088f7771101a1454084ec61d4da2d52c0ca9e4ec301a145404930d5ccda2d52c08206f6f301a14540cc9bc3b5da2d52c0d5bc998702a145406c6578a2da2d52c0e17ec00303a14540c651b989da2d52c02e3075a103a145400d011b6bda2d52c0ce0d976604a14540255af278da2d52c0b6cbc86a04a1454055f59782da2d52c00aca236e04a14540605b9ab6da2d52c03f81c17f04a1454090526408db2d52c06f33709b04a145406c1dc132db2d52c051ecb2a904a1454001dafbf9db2d52c03f0bf8eb04a1454083a10e2bdc2d52c04b43e8fb04a1454029f114cdde2d52c0b0928fdd05a14540cad1d2cbde2d52c0800ef3e505a145401861e52bdc2d52c0453ef90505a14540e3c0502cdc2d52c0c245387705a14540a71bcd36dc2d52c03fc3407c05a145400652184adc2d52c0a4fe7a8505a14540609a7d79dc2d52c0ebf2f79c05a1454006c2a96add2d52c015a0b7c205a14540050000002f6f6990dd2d52c0dabb500a04a14540e28c0695dd2d52c0818af4ec03a14540e28c0695dd2d52c0f8020efc03a14540fae5dda2dd2d52c0ecf82f1004a145402f6f6990dd2d52c0dabb500a04a14540
  bbox:
  - -72.7168589
  - 43.2578348
  - -72.7164562
  - 43.2580643
publishable: false
---

# 79000233 — Simons' Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.5/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story gable-front brick inn, locally made brick 9-course American bond, slate gable roof, 5x3-bay c.40x36ft, cut granite foundation (Section 7).
- Distinguishing 3-story wood-frame porch across front gable facade, four chamfered posts, molded rail turned balusters, flush-board porch gable with painted name.
- Soapstone sills/keystone, 12/12 rear gable windows, 1.5-story wood ell rear. Photos viewed.

## Match decision

confident-ish (nearest 3.1m, score 36.9). Chosen 955d3a22-f44e-49c1-afa1-79286a9f8aea score 36.9, dist 3.1m,
area 393.5m2, Overture height 10.9, name None,
evidence ['dist 3.1m']. Anchor = footprint ring vertex-mean
(-72.716610958, 43.25795279), never the NRHP point [-72.71643801799996, 43.25797088100006].
Footprint problem: footprint merges inn+ell+porch; porch modelled projecting, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/ridge 10.8m; Overture height 10.9m.
4. Judge gate (stage 3, HELD mean 2.5/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Documented c.40x36 ft inn partitioned at the east end of the stretched merged block (trim partition at u=0.2, flush-board gable over the porch), three-story front porch given rails/balusters at every tier, arched top tier, chamfered square posts and a plain name band on the porch gable; oversized ell re-materialled in light wood (trim) instead of brick, granite foundation band and soapstone sill strips added.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
