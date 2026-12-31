---
nrhp_ref: '77000107'
name: Stellafane Observatory
state: vermont
county: Windsor
city: North Springfield
address: S of North Springfield off Breezy Hill Rd.
gers_id: 1a8dc86d-7fb9-4f03-8f02-c452b823edf0
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified:
  main gable steepened, observatory rebuilt as separate circular concrete structure with dome, flag mast
  with ox-yoke, motto band, porch rails/columns, pink clubhouse retained. Still held: dome is a dark cone
  not the white hemisphere in photo 5, motto illegible, ell/porch muddled.'
lon: -72.5190511
lat: 43.278015833333335
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000107
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified:
    main gable steepened, observatory rebuilt as separate circular concrete structure with dome, flag
    mast with ox-yoke, motto band, porch rails/columns, pink clubhouse retained. Still held: dome is a
    dark cone not the white hemisphere in photo 5, motto illegible, ell/porch muddled.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 2.5
footprint_problem: footprint merges clubhouse+ell; observatory cylinder modelled at corner per description,
  flagged
sculpt: sculpt.py
anchor:
  lon: -72.5190511
  lat: 43.278015833333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007fd877ea362152c0478d093197a34540ae11c138382152c04dc00a4b97a34540d18b7f44382152c0b35da10f96a34540b3582f2b392152c0e9143f2196a34540a1325937392152c0c6fcdcd094a34540912c6002372152c08a123ea594a345407fd877ea362152c0478d093197a34540
  bbox:
  - -72.5191172
  - 43.2779738
  - -72.5189768
  - 43.2780546
publishable: false
---

# 77000107 — Stellafane Observatory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Stellafane Pink Clubhouse: main section 1924 rectangular 20x24ft, one-story 11x13ft ell southwest 1926 (Section 7).
- Gable end exposed vertical ribs, wide bargeboards incised motto, flag mast through gable peak with ox-yoke symbol.
- 1930-31 observatory: one-story 8x10ft wood section + circular reinforced concrete telescope structure, vertical flush boards, wood shingle gable. Photos viewed.

## Match decision

confident-ish (named Pink Clubhouse, 11.7m, polygon, score 73.2). Chosen 1a8dc86d-7fb9-4f03-8f02-c452b823edf0 score 73.2, dist 11.7m,
area 76.0m2, Overture height 6.1, name 'Stellafane Pink Clubhouse',
evidence ['dist 11.7m', 'polygon-overlap 1.00', "name-sim 0.60 'Stellafane Pink Clubhouse'"]. Anchor = footprint ring vertex-mean
(-72.5190511, 43.278015833333335), never the NRHP point [-72.51920374695155, 43.27789506812098].
Footprint problem: footprint merges clubhouse+ell; observatory cylinder modelled at corner per description, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.4m/ridge 5.8m; Overture height 6.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2.5, openings_bays 2, features 1.5, materials_color 3, footprint_fit 2.5).
Largest discrepancy: Pink clubhouse colour captured but steep gable (photos 1/3) is too shallow and observatory circular concrete structure/dome (photo 5) is absorbed into the roof as a pink turret with cone cap; flag mast/ox-yoke/bargeboard motto absent, ell/porch muddled.

Stage-5 changes, addressing that discrepancy first: main gable steepened; observatory rebuilt as separate circular concrete structure with dome beside a wood section (no pink roof turret); flag mast with ox-yoke through the peak, bargeboard motto band and gable triangle, porch rail/columns. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
