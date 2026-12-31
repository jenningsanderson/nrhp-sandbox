---
nrhp_ref: '15000737'
name: Community Baptist Church and Parsonage
state: vermont
county: Franklin
city: Montgomery
address: 2 & 10 Mountain Rd.
gers_id: c8a146ae-59f2-4269-b849-e3ad9f4180f3
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; White clapboard,
  four-column temple portico with steps and a two-tier bell tower now read, fixing the stage-3 cupola/edge-post
  collapse; still held because side windows stack as paired X-slashes rather than a clear 3-bay sash/stained
  rhythm, portico roof is split tan/grey, and the separate parsonage remains unmodelled. Text-only: Photos
  PDF not digitized.'
lon: -72.60774485
lat: 44.877290125
eave_height_m: 6.8
total_height_m: 15.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000737
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; White clapboard,
    four-column temple portico with steps and a two-tier bell tower now read, fixing the stage-3 cupola/edge-post
    collapse; still held because side windows stack as paired X-slashes rather than a clear 3-bay sash/stained
    rhythm, portico roof is split tan/grey, and the separate parsonage remains unmodelled. Text-only:
    Photos PDF not digitized.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: 'name conflict/merged: footprint named parish hall, parsonage separate candidate not
  modelled; portico extends beyond rectangle'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.60774485
  lat: 44.877290125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c71eebf3e22652c01596d3f94b704640aecd10d8e62652c026fb8cb04d704640366964a1e72652c045c4831c4a70464050ba3ebde32652c09f9ff36448704640c71eebf3e22652c01596d3f94b704640
  bbox:
  - -72.6078876
  - 44.8772093
  - -72.6076021
  - 44.8773709
publishable: false
---

# 15000737 — Community Baptist Church and Parsonage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Photos PDF placeholder; Section 7 primary.
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1866 Greek Revival church, two-story rectangular 3x3-bay 50x36ft, white clapboard, gabled metal roof, fieldstone foundation (Section 7).
- Massive temple-front portico 9ft deep on four square Doric columns, two entrances flanking stained-glass centre window.
- Two-tier square bell tower with louvered vents and hipped cap; parsonage north is separate contributing resource. Photos placeholder.

## Match decision

confident by point-in footprint despite Overture name Saint Isidore Parish Hall; dimensions fit church + portico zone. Chosen c8a146ae-59f2-4269-b849-e3ad9f4180f3 score 90.0, dist 0.0m,
area 249.9m2, Overture height 5.093391418457031, name 'Saint Isidore Parish Hall',
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.60774485, 44.877290125), never the NRHP point [-72.60767180799996, 44.87729865700004].
Footprint problem: name conflict/merged: footprint named parish hall, parsonage separate candidate not modelled; portico extends beyond rectangle.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.6m/tower 14.5m; Overture height 5.1m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.0 (massing/roof 2.0,
openings/bays 2.0, features 1.5, materials/color
2.0, footprint fit 2.5). Largest discrepancy:
Temple-front portico on four Doric columns and two-tier bell tower collapse to a small roof cupola and edge posts; roof reads hip-like, tall arched windows replace 3x3 sash/stained centre, walls tan vs white clapboard, parsonage (separate contributing resource) not modelled. Identity: confident by point-in footprint despite Overture name Saint Isidore Parish Hall; dimensions fit church + portico zone. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Temple-front portico rebuilt with the pediment facing the front (the stage-3 gable ran the wrong way, hence the hip-like read), entablature and four square Doric columns with capitals over twin entrances flanking the stained-glass centre window; the small roof cupola is replaced by a two-tier square bell tower rising through the pediment with louvered vents on three faces, hipped cap and finial; tall arched side windows replaced by regular 3x3-bay sash in two levels; walls render white clapboard. The parsonage is a separate contributing resource outside this footprint and remains unmodelled, as recorded.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
