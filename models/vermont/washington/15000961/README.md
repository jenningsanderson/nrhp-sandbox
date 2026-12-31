---
nrhp_ref: '15000961'
name: Aldrich Public Library
state: vermont
county: Washington
city: Barre
address: 6 Washington St.
gers_id: caea293c-e17b-458b-9e72-7ee4fd55d942
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Projecting centre
  pavilion with closed pediment, granite columns, steps and double doors now legible; buff brick with
  cream belt courses correct. Side 3x3-bay rhythm is sparse and the 2000 rear addition still dominates
  as an undifferentiated mass.
lon: -72.50085810769231
lat: 44.197657061538465
eave_height_m: 9.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000961.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000961.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000961
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Projecting centre
    pavilion with closed pediment, granite columns, steps and double doors now legible; buff brick with
    cream belt courses correct. Side 3x3-bay rhythm is sparse and the 2000 rear addition still dominates
    as an undifferentiated mass.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3.5
  - 3.5
  - 3
footprint_problem: footprint includes 2000 rear addition; modelled as single mass with historic front
  pavilion, addition not distinguished
sculpt: sculpt.py
anchor:
  lon: -72.50085810769231
  lat: 44.197657061538465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000007c911a240e2052c0535914765119464004a337810e2052c08f71c5c55119464009fb7612112052c0cd45329a4b1946404b3558dd0f2052c0aa89f4914a194640feae192a102052c0c2e567d949194640f8dad8910f2052c0a5e661574919464081c17f040f2052c0ed2296de481946401c412ac50e2052c028976b7649194640cf9211610d2052c01defe945481946407d4166c20a2052c01f0a0b934e19464083b982120b2052c0cc67d4d74e194640dd499fb10a2052c0d7b331c04f1946400bc2cbc20d2052c088241f60521946407c911a240e2052c05359147651194640
  bbox:
  - -72.501042
  - 44.1975181
  - -72.5006527
  - 44.1978264
publishable: false
---

# 15000961 — Aldrich Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1907-08 Classical Revival library, two stories, 3x3 bays, steel frame, buff brick veneer, flat built-up asphalt roof, extensive Barre granite belt courses/lintels/entry pediment and columns (Section 7).
- South facade projecting centre bay, two-story pavilion with closed pediment, five granite steps to double oak doors; rear 2000 addition roughly doubling size inside footprint.
- Creamy white exterior woodwork, dark metal windows. Photos PDF placeholder; text only.

## Match decision

confident (point-in-footprint, named, score 115). Chosen caea293c-e17b-458b-9e72-7ee4fd55d942 score 115.0, dist 0.0m,
area 603.7m2, Overture height 11.0, name 'Aldrich Public Library',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Aldrich Public Library'"]. Anchor = footprint ring vertex-mean
(-72.50085810769231, 44.197657061538465), never the NRHP point [-72.50087799999994, 44.19765800000005].
Footprint problem: footprint includes 2000 rear addition; modelled as single mass with historic front pavilion, addition not distinguished.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.4m flat, pediment to 12.0m; Overture height 11.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.7 (massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 3, footprint fit 3). Largest discrepancy: Projecting centre pavilion is a tiny blank bay: closed pediment, granite columns, five steps and double oak doors are barely legible, 3x3-bay rhythm is sparse X windows, and the 2000 rear addition dominates as an undifferentiated mass. Buff-brick beige is plausible but granite belt courses render as grey X strips. Photos placeholder, judged on Section 7.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Enlarged the projecting centre pavilion with closed pediment and disc, granite columns, entablature, five steps and double oak doors, turned the granite belt courses cream against the buff brick, added front pilasters for the 3x3-bay rhythm, widened windows, and divided the 2000 rear addition with its own roof slab and division band. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
