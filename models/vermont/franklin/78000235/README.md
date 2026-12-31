---
nrhp_ref: '78000235'
name: Enosburg Opera House
state: vermont
county: Franklin
city: Enosburg Falls
address: 31 Depot St.
gers_id: 6a9fd8c3-370e-47b7-be36-4c59b88bc62f
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; White clapboard
  colour and tall facade windows improve on stage 3, but the 3.5-story stair tower still reads as a squat
  pyramidal cap flattened into an oversize flat hip roof slab; blind oculus, bands and dentil entablature
  barely read and stained-glass bays remain dark slashes, so still held.
lon: -72.80211702
lat: 44.908657829999996
eave_height_m: 8.6
total_height_m: 15.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000235
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; White clapboard
    colour and tall facade windows improve on stage 3, but the 3.5-story stair tower still reads as a
    squat pyramidal cap flattened into an oversize flat hip roof slab; blind oculus, bands and dentil
    entablature barely read and stained-glass bays remain dark slashes, so still held.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  - 3.0
footprint_problem: merged hall/tower footprint; tower roof simplified as steep hip/pyramid
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.80211702
  lat: 44.908657829999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000db0539de533352c07b6af5d555744640a4cc6152573352c03348669a55744640aa8c3512573352c0eaf648394e7446403e1b5eb5573352c05b3c612e4e744640fd42d9a5573352c0c121af624c7446402d57e47c563352c0b517d1764c7446403f94c382563352c0d344e91c4d74464093c90457543352c0fcf1a8424d7446400a2b1554543352c0029b73f04c744640298c7791533352c05094dffd4c744640db0539de533352c07b6af5d555744640
  bbox:
  - -72.8022283
  - 44.9085811
  - -72.8019756
  - 44.9088695
publishable: false
---

# 78000235 — Enosburg Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1892 opera house, large frame building, three-bay south facade with attached stair tower c.3.5 stories, narrow clapboards (old-form Section 7).
- Tower bands/stringcourse/shingle flare, blind oculus, dentil entablature, pyramidal slate roof with round-arch dormers/finial.
- Main block modified hip slate roof, recessed centre entry, tall stained-glass windows, blank rear; photo confirms tower/hall.

## Match decision

confident: point-in footprint. Chosen 6a9fd8c3-370e-47b7-be36-4c59b88bc62f score 90.0, dist 0.0m,
area 510.6m2, Overture height 13.2, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.80211702, 44.908657829999996), never the NRHP point [-72.80206427699994, 44.90872246600003].
Footprint problem: merged hall/tower footprint; tower roof simplified as steep hip/pyramid.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.6m/hall ridge 12.4m/tower 15.2m; Overture height 13.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.1 (massing/roof 2.0,
openings/bays 2.0, features 1.5, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
Attached 3.5-story stair tower with pyramidal slate roof, blind oculus, bands and dentil entablature is flattened into the hall roof; modified-hip roof geometry is chaotic, tall stained-glass/three-bay facade sparse X windows, walls tan vs narrow clapboard. Identity: confident: point-in footprint. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Stair tower rebuilt as a full attached 3.5-story volume at the front corner (stage 3 spread it over the whole merged footprint and flattened it into the hall roof): tower bands/stringcourse, shingle flare, dentil entablature with brackets, blind oculus, arched tower windows, pyramidal slate roof with a dormer in its front face and finial. Hall roof is a clean modified hip with flat deck; three-bay facade has tall stained-glass arched windows and a recessed centre entry with steps; walls render narrow white clapboard; the chaotic oversize pyramid and floating dormer are gone.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
