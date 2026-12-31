---
nrhp_ref: '100010791'
name: Fletcher Memorial Library
state: vermont
county: Windsor
city: Ludlow Village
address: 88 Main Street
gers_id: b34cf5a4-b947-42ba-a677-3f772c550559
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix verified
  (substitute sources): Latin Cross plan with transept/cross gables, pedimented Doric entrance with coat-of-arms
  roundel, limestone quoins, red brick/green slate. Still held: roof remains an oversized green hip/gable
  mass swallowing the cross plan, festoon detail barely legible, footprint merges 1901 plan + 1964 wing.'
lon: -72.69459946363637
lat: 43.39663590909091
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010791.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010791.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010791
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix verified
    (substitute sources): Latin Cross plan with transept/cross gables, pedimented Doric entrance with
    coat-of-arms roundel, limestone quoins, red brick/green slate. Still held: roof remains an oversized
    green hip/gable mass swallowing the cross plan, festoon detail barely legible, footprint merges 1901
    plan + 1964 wing.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: footprint merges 1901 cross plan + 1964 wing; modelled as main + wing blocks, substitute
  sources, flagged
sculpt: sculpt.py
anchor:
  lon: -72.69459946363637
  lat: 43.39663590909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000001103b8b4752c52c0c029070ec3b24540fa36b34c752c52c0e4d1d73dc3b2454095884be9742c52c0c7342e77c1b245407d91d096732c52c0ea663513c2b245403c4382f3732c52c05ad427b9c3b24540123a9e85732c52c0d17a53ecc3b245408f447930732c52c00e3d1867c2b245406d5dc53d712c52c0ef09c84dc3b245408aa1e6f5712c52c07de65196c6b24540a88f1bd9702c52c0c464051ac7b24540d298ff46712c52c06feaa80fc9b24540d7aebfdb722c52c0c9079854c8b245400d7d66ff722c52c0933655f7c8b245402446cf2d742c52c07c3c3e6bc8b24540ee77280a742c52c01d4eaac7c7b24540f3bbfac2752c52c0d673d2fbc6b24540056fa35c752c52c02a1c412ac5b24540bed3ae53762c52c018552bb8c4b245407c293c68762c52c0a1664815c5b2454004352152782c52c0a857ca32c4b245402ee57cb1772c52c0f085c954c1b2454094579d8b752c52c01a47f652c2b245401103b8b4752c52c0c029070ec3b24540
  bbox:
  - -72.6948438
  - 43.396525
  - -72.6943877
  - 43.3967609
publishable: false
---

# 100010791 — Fletcher Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute: VT SHPO nomination form via web search 2026-12-30.
- 1901 red brick Renaissance Revival library, single story, Latin Cross plan, green slate roof, limestone quoining/cornice, arched windows with limestone festoons.
- Pedimented central entrance with Doric pilasters, broken pediment + Fletcher coat of arms; 1964 children's wing southwest, subservient brick with arched windows.

## Match decision

confident (named, point-in-footprint, score 115). Chosen b34cf5a4-b947-42ba-a677-3f772c550559 score 115.0, dist 0.0m,
area 517.5m2, Overture height 9.6, name 'Fletcher Memorial Library',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Fletcher Memorial Library'"]. Anchor = footprint ring vertex-mean
(-72.69459946363637, 43.39663590909091), never the NRHP point [-72.69448999999997, 43.39671000000004].
Footprint problem: footprint merges 1901 cross plan + 1964 wing; modelled as main + wing blocks, substitute sources, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m/hip 8.8m single tall story; Overture height 9.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 3.5, footprint_fit 2.5).
Largest discrepancy: Substitute-source: red brick/green slate and 1964 wing read, but Latin Cross plan becomes a simple rectangle with oversized hip roof, pedimented Doric entrance/broken pediment/coat of arms absent (triple arch instead), limestone quoining/festoons missing, stray tower-like block at rear.

Stage-5 changes, addressing that discrepancy first: Latin Cross plan with transept arm and cross gables replacing the oversized hip; pedimented Doric entrance with pilasters, entablature and coat-of-arms roundel; limestone quoins and festoon swags. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
