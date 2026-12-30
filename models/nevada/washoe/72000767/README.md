---
nrhp_ref: 72000767
name: Lake Mansion
state: nevada
county: washoe
city: Reno
address: Adjacent to the Centennial Coliseum on U.S. 395
gers_id: e1882f37-e624-4ebc-9c20-34555d27d9a7
overture_version: 3
status: finished
held_reason: null
lon: -119.8159313875
lat: 39.5225805375
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000767.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000767.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000767
sculpt: sculpt.py
anchor:
  lon: -119.8159313875
  lat: 39.5225805375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 01030000000100000009000000196c8f8337f45dc0480268efe7c24340711e4e603af45dc0251818c3e6c243407d42d19739f45dc0805b1c3ae2c24340dd7bb8e438f45dc0aa36ee83e2c243401fca068838f45dc0d5038b68e0c24340a9e4f79136f45dc0da1ce736e1c243400def833d37f45dc0f66ba11ae5c243409648580a37f45dc07f219a2fe5c24340196c8f8337f45dc0480268efe7c24340
  bbox:
  - -119.816063
  - 39.5224734
  - -119.8158307
  - 39.5227031
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 72000767 — Lake Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1877 2-story frame Victorian 36ft square, 5/12 hipped roof truncated widow's walk, 1x8 redwood white, 6ft 1-story veranda three sides Italianate turned balusters columns 12ft centres ornate brackets cornice, 12ft/10ft ceilings, stone foundation porch 30in. Moved to Court St facing north. Photo1 white square house wrap veranda hip roof.

## Match decision

REASSIGNED moved building: tranche candidates at old Coliseum point (top Olive Garden) rejected; chosen e1882f37 Lake Mansion Arts and Cultural Center v3 from Overture cache at Court St site, bbox22x26m height7.18, flagged rematch.
Chosen GERS `e1882f37-e624-4ebc-9c20-34555d27d9a7` v3, score 0, dist 0 m,
area 430 m². Anchor = footprint ring vertex-mean (-119.8159313875, 39.5225805375),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -8.2..8.2 m, v -8.2..8.2 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.93, 0.91, 0.85, 1] (clapboard), roof [0.38, 0.36, 0.34, 1], accent [0.7, 0.62, 0.5, 1].
Eave 7.6 m, total 10.2 m (nomination/photo proportion;
Overture height 7.176).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 72000767 Lake Mansion

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3.5/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Veranda brackets/balusters and stone foundation simplified; rematch to moved Court St site needs verification.
footprintProblem: unsure-match

## Assessment
Square two-story white frame house, hipped roof with truncated widow's walk and three-side veranda match photo/text.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Verify moved-site footprint, add Italianate brackets/turned balusters and foundation.
