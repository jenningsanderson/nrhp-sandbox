---
nrhp_ref: '71000060'
name: Windsor House
state: vermont
county: Windsor
city: Windsor
address: N. Main St., N of jct. of Main and State Sts.
gers_id: 60153881-121d-4d33-bd45-701a5d1869f1
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix verified:
  6-column Doric portico completed with entablature, pediment, gable roof and apex fanlight; ell porch
  added, dormers on the roof slope with no holes. Still held: main roof oversized, balcony is a bare slab,
  footprint merges main+ell.'
lon: -72.38593210833334
lat: 43.48232958333333
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000060
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix verified:
    6-column Doric portico completed with entablature, pediment, gable roof and apex fanlight; ell porch
    added, dormers on the roof slope with no holes. Still held: main roof oversized, balcony is a bare
    slab, footprint merges main+ell.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: footprint merges main+ell; portico modelled projecting east, flagged
sculpt: sculpt.py
anchor:
  lon: -72.38593210833334
  lat: 43.48232958333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000087d569eeb21852c0f9403c5cbcbd454087d569eeb21852c0cf79d7eabcbd45408266214bb01852c0cf79d7eabcbd45408266214bb01852c0cdddf824c1bd454051604bd9b31852c0cdddf824c1bd454051604bd9b31852c0f33b4d66bcbd4540099ae0e5b31852c0f33b4d66bcbd4540099ae0e5b31852c099f04bfdbcbd4540626c7c81b41852c02eb022febcbd4540f72b5382b41852c0ee28290bbabd45403f541a31b31852c05969520ababd454075f4ae30b31852c0f9403c5cbcbd454087d569eeb21852c0f9403c5cbcbd4540
  bbox:
  - -72.3860174
  - 43.48224
  - -72.3857601
  - 43.4824568
publishable: false
---

# 71000060 — Windsor House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Brick hotel, rectangular main block, five-bay east front, load-bearing masonry, asphalt main roof/slate ell roof (Section 7).
- Prominent entrance portico: colonnade of six Doric columns, partially enclosed second-floor balcony, narrow entablature, front gable with wood fanlight at apex.
- Wooden porch south side of ell; dormers added, shutters removed. Photos viewed.

## Match decision

confident (point-in-footprint, score 90). Chosen 60153881-121d-4d33-bd45-701a5d1869f1 score 90.0, dist 0.0m,
area 317.8m2, Overture height 9.1, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.38593210833334, 43.48232958333333), never the NRHP point [-72.38583143299996, 43.48233663600007].
Footprint problem: footprint merges main+ell; portico modelled projecting east, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.2m; Overture height 9.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5, openings_bays 2.5, features 1.5, materials_color 3, footprint_fit 2.5).
Largest discrepancy: Signature 6-column Doric portico has columns and balcony slab but no portico roof/pediment/fanlight, leaving it floating; main roof shows red triangular gable/hip confusion and dormer holes, ell porch absent.

Stage-5 changes, addressing that discrepancy first: portico completed with entablature, front pediment, gable roof and apex fanlight, Doric capitals/bases; ell south porch with columns and rail; dormers moved onto the roof slope (no gable/hip holes). Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
