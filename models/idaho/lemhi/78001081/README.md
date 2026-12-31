---
nrhp_ref: '78001081'
name: Shoup Building
state: idaho
county: lemhi
city: Salmon
address: Center and Main Sts.
gers_id: 574577a3-63b9-4b33-9bc5-d4dac1f6f0cd
overture_version: 2
status: held
lon: -113.893380437
lat: 45.175054913
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001081
sculpt: sculpt.py
anchor:
  lon: -113.893380437
  lat: 45.175054913
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f12087d228795cc0e027b3e66c9646403d258c0b2c795cc0386744696f964640ee6767872e795cc08f4f6d15699646403c7e141a2d795cc04e1e60f7679646404e733cb02d795cc05a5c887a66964640599187742e795cc0540fe2146796464035875a892f795cc020eeea5564964640842d76fb2c795cc07a6d365662964640f12087d228795cc0e027b3e66c964640
  bbox:
  - -113.8935264
  - 45.174876
  - -113.8931166
  - 45.175275
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001081 — Shoup Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story local brick commercial block, upper cut-stone segmental arches/sills, brick cornice red-white band, stone plaque (lettering not modelled), side brick segmental arches, rear warehouse/addition in envelope, remodeled storefront. Photo front/side from southeast, narrow front long side flat roof.

## Match decision

Chosen top candidate 574577a3 (634.5 m2, point-in-footprint, 0.0 m): merged commercial envelope at Center/Main; three-story narrow-front Shoup block modelled at evidence size 12.0x32.0 m in the front (SW) portion, rear warehouse/addition envelope left empty. Rejected 210dc085 (263.6 m2 sliver, 5.5 m) and 9aa33ebc (1003.1 m2 merged, 12.2 m). Address/point cluster on Main St is imprecise - merged/assumptive flagged. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `574577a3-63b9-4b33-9bc5-d4dac1f6f0cd` v2, score 90.0, dist 0.0 m, area 634.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.893380437, 45.175054913), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.0x32.0 m block on footprint axes (u at 152°, front at +v, centre offset OU=0.0 OV=1.1 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 10.2 m / total 11.0 m from nomination form and
photo proportion. Palette wall [0.62, 0.32, 0.22, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture brick. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: flat parapeted roof retained and strengthened (parapet cap, red-over-white cornice bands, dentil brackets front and long side); massing split into three-storey front Shoup block + lower rear warehouse/addition within the merged envelope; regular segmental-arch windows front/sides/rear and regular storefront bays; larger stone plaque. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Four segmental-arch upper front bays (photo) both floors; strong dark storefront glazing with piers and entablature band; rear warehouse demoted (6.4 m) in merged envelope; dark glazing. Merged cap stands. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 78001081 Shoup Building (lemhi, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 2/3/2/3/4 = 2.8
Verdict: HELD
Largest discrepancy: Steep hip/pyramidal roof replaces the flat parapeted roof, changing the whole silhouette
footprintProblem: none

Photo: three-story brick block, flat roof, brick cornice with red-white band, regular segmental-arch windows on narrow front and long side, remodeled storefront. Model openings are broadly regular but star mullions and weak cornice/plaque/storefront; point-in-footprint identity strong. Fix: flat roof/parapet, stronger cornice band, plain sash with segmental arches.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 3/2/3/3/3 = 2.8
Verdict: HELD
Largest discrepancy: Flat parapet/cornice restored, but front shows only two upper bays against the photo's four and storefront is a single weak X-paned bay
footprintProblem: merged (point-in 634.5 m2 commercial envelope, evidence-size block in front portion)

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Segmental bays and storefront improved, but front still reads two-bay and rear warehouse in merged commercial envelope dominates
footprintProblem: merged
