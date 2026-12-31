---
nrhp_ref: '03001541'
name: Congregational Church of Ludlow
state: vermont
county: Windsor
city: Ludlow
address: 48 Pleasant St.
gers_id: 149a7c98-aa7b-4843-9977-68651a166156
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; Stage-5 fix verified:
  round tapered turret with open colonnaded belfry and bell roof replaces the square tower, cross-gable
  dormer enlarged. Still held: turret is far too small/short vs the multi-story tower with window bands
  in photos, arched gable window bank not legible, mass sprawls into low disjoint wings, shingle walls
  flat brown, assumptive match.'
lon: -72.69656653333332
lat: 43.397309549999996
eave_height_m: 5.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001541
quality:
  verdict: HELD
  score: 2.4
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; Stage-5 fix verified:
    round tapered turret with open colonnaded belfry and bell roof replaces the square tower, cross-gable
    dormer enlarged. Still held: turret is far too small/short vs the multi-story tower with window bands
    in photos, arched gable window bank not legible, mass sprawls into low disjoint wings, shingle walls
    flat brown, assumptive match.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 2
footprint_problem: assumptive match (score 33.9); tower position inferred at roof valley, flagged
sculpt: sculpt.py
anchor:
  lon: -72.69656653333332
  lat: 43.397309549999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000973cf94f922c52c0010baa57dbb245406e8f392a922c52c0ac4896ddddb24540496b67f3932c52c05fab4e18deb24540a29cc310942c52c0cb958b42dcb2454031f54e60952c52c0dd007d6cdcb24540e92ee46c952c52c042fa3779dbb24540422cf6f2962c52c024e18cabdbb24540dc4ce031972c52c00964c0a3d7b2454072fe81cd942c52c0e58ddd4fd7b24540310ff4ab942c52c09d798379d9b24540a873a0e2932c52c02c065960d9b24540678412c1932c52c0e3f1fe89dbb24540973cf94f922c52c0010baa57dbb24540
  bbox:
  - -72.6967282
  - 43.3971958
  - -72.6964212
  - 43.3974028
publishable: false
---

# 03001541 — Congregational Church of Ludlow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1891-92 Shingle Style church, asymmetrical 2.5 stories, wood-shingled walls, cross-gable slate roof, fieldstone foundation (Section 7).
- Steep side-gable main block, large centered cross-gable dormer, slightly tapered bell tower with open colonnaded belfry under slate bell roof.
- One-story side-gable projection, enclosed former porch, large brick ridge chimney, bank of gable windows. Photos viewed.

## Match decision

weak-assumptive defensible: nearest footprint 6.1m, 287m2 multi-block plan matching church+projection; named United Church footprint 198m away is same congregation's other building, rejected. Chosen 149a7c98-aa7b-4843-9977-68651a166156 score 33.9, dist 6.1m,
area 287.2m2, Overture height 7.5, name None,
evidence ['dist 6.1m']. Anchor = footprint ring vertex-mean
(-72.69656653333332, 43.397309549999996), never the NRHP point [-72.69665983599998, 43.397146288000044].
Footprint problem: assumptive match (score 33.9); tower position inferred at roof valley, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.4m/ridge 9.6m, tower 13.6m from 2.5 stories; Overture height 7.5m under-reads tower.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.00/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Round tapered turret with open colonnaded belfry and bell roof (photos 2-3) becomes a square solid tower with pyramid cap; large centered cross-gable dormer and bank of gable windows missing, mass sprawls into low disjoint wings, shingle walls flat brown.

Stage-5 changes, addressing that discrepancy first: square tower replaced by round tapered turret with open colonnaded belfry and bell roof; cross-gable dormer enlarged with a bank of three arched windows; shingle walls lightened. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
