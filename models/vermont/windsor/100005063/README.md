---
nrhp_ref: '100005063'
name: Fire District No. 2 Firehouse
state: vermont
county: Windsor
city: Chester
address: 716 Depot St.
gers_id: eabb6060-926e-4794-95b9-c91441192f57
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix verified
  (substitute sources): taller north hose tower vs shorter south belfry, steep mansard caps with crown
  bands, arched tower windows, slatted sliding vehicle door with track. Still held: towers are largely
  blank blocks with molded crowns barely legible, main block oversized/plain, tower positions inferred;
  mean below pass bar.'
lon: -72.58914419999999
lat: 43.2700914
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005063
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix verified
    (substitute sources): taller north hose tower vs shorter south belfry, steep mansard caps with crown
    bands, arched tower windows, slatted sliding vehicle door with track. Still held: towers are largely
    blank blocks with molded crowns barely legible, main block oversized/plain, tower positions inferred;
    mean below pass bar.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3
footprint_problem: tower positions inferred at footprint corners from description, flagged; substitute
  sources only
sculpt: sculpt.py
anchor:
  lon: -72.58914419999999
  lat: 43.2700914
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006e032d13b42552c043948a2194a2454056e938c8b52552c06d6f5c6b94a245405b615518b62552c098e60c7b90a24540e5c06158b42552c0458c8d2f90a245408c8f053bb42552c0c1d54b9d91a24540eb3b1ae2b32552c04a5d328e91a24540aa4c8cc0b32552c0fc8ba03193a245406e1a3625b42552c09d83674293a245406e032d13b42552c043948a2194a24540
  bbox:
  - -72.5892392
  - 43.2700252
  - -72.5890962
  - 43.2701544
publishable: false
---

# 100005063 — Fire District No. 2 Firehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute: VT SHPO nomination summary + Wikipedia 2026-12-30.
- 1879 Second Empire firehouse, 2.5-story frame, gabled slate roof, clapboard, main block 24.5x40.5ft, vehicle entrance south facade sliding door.
- Unique dual towers with mansard roofs + molded crowns: taller north hose tower, shorter south belfry tower; meeting hall second story.

## Match decision

confident (named, point-in-footprint, score 115). Chosen eabb6060-926e-4794-95b9-c91441192f57 score 115.0, dist 0.0m,
area 126.4m2, Overture height 11.6, name 'Fire District No. 2 Firehouse',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Fire District No. 2 Firehouse'"]. Anchor = footprint ring vertex-mean
(-72.58914419999999, 43.2700914), never the NRHP point [-72.58920199999994, 43.270073000000025].
Footprint problem: tower positions inferred at footprint corners from description, flagged; substitute sources only.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.4m, towers 13.2/11.4m; Overture height 11.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3, openings_bays 2.5, features 2.5, materials_color 2.5, footprint_fit 3).
Largest discrepancy: Substitute-source: dual towers present but both are plain solid blocks with pyramid caps, no mansard profile/molded crowns or height distinction legible, vehicle sliding door brown and oversized, windows brown; tower positions inferred.

Stage-5 changes, addressing that discrepancy first: taller north hose tower vs shorter south belfry tower, steep mansard caps with molded crown bands/caps and arched tower windows; vehicle sliding door rebuilt on the south wall with slats and track. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
