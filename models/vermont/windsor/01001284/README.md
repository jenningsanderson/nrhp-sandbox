---
nrhp_ref: 01001284
name: Emerson, Ezekiel, Farm
state: vermont
county: Windsor
city: Rochester
address: VT 73
gers_id: 67223a2b-1974-49af-a25a-3876d921ff5e
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; Stage-5 fix verified:
  wraparound porch now has sloped roofs, deck, stout columns, frieze and railings, and ells carry upper
  windows. Still held: massing reads as two oversized separated gabled blocks rather than the 1.5-story
  house with 2-story ells in the photos, porch ornament is generic, front gable nearly blank, merged footprint.'
lon: -72.82201540377358
lat: 43.85535336226415
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001284.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001284.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001284
quality:
  verdict: HELD
  score: 2.4
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; Stage-5 fix verified:
    wraparound porch now has sloped roofs, deck, stout columns, frieze and railings, and ells carry upper
    windows. Still held: massing reads as two oversized separated gabled blocks rather than the 1.5-story
    house with 2-story ells in the photos, porch ornament is generic, front gable nearly blank, merged
    footprint.'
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
footprint_problem: merged/complex footprint; house mass modelled in two sub-blocks inside footprint, barn/milkhouse
  excluded, flagged assumptive
sculpt: sculpt.py
anchor:
  lon: -72.82201540377358
  lat: 43.85535336226415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000036000000faec2532983452c06323b5f578ed45405e0ebbef983452c0557df8437ded4540828879fb983452c0439c3d867ded4540a6023807993452c0eff906cb7ded45403bc20e08993452c0d7b738cf7ded4540ff1c8b12993452c0eff906cb7ded45405249f839993452c00d41c4bc7ded4540345e5f90993452c0f5d0e39c7ded4540bd2a61b7993452c0a8d7778f7ded45406a9f330e9a3452c09067976f7ded45405eac5e349a3452c0aeae54617ded45409fe0078c9a3452c0963e74417ded4540fe2d5cb19a3452c0b48531337ded4540d421dc099b3452c09c1551137ded45409faf592e9b3452c04f1ce5057ded45400a63b0879b3452c0a2ec2de57ced45403f3157ab9b3452c055f3c1d77ced45403fa484059c3452c0a8c30ab77ced4540ecbc32149c3452c02b4602b27ced454051f86c1d9c3452c00d2d57e47ced4540cea387469c3452c0073cd5c67ded4540c282a0489c3452c0727cfec57ded45400f9315689c3452c04f0240ba7ded45400f0643c29c3452c00d13b2987ded4540b01413e59c3452c055d91c8c7ded45405068fe3d9d3452c013ea8e6a7ded4540509610629d3452c0c6f0225d7ded454092cab9b99d3452c019c16b3c7ded4540f1170edf9d3452c0ccc7ff2e7ded45404a777c209e3452c0f013ac167ded4540eb573a1f9e3452c0b4571f0f7ded4540c1d88c1d9e3452c0e4dbbb067ded4540a363bd079e3452c0851b3a877ced454074c817fe9d3452c0d2b8814c7ced4540eb121fe99d3452c0f07508d27bed45405c5837de9d3452c02cd670917bed4540686215ca9d3452c05cd0d61c7bed454044e856be9d3452c086f35fd67aed4540af1177ab9d3452c0c72aa5677aed45402c78769e9d3452c074d0251c7aed45406e39f29b9d3452c09217e30d7aed454044ba449a9d3452c06e9d24027aed4540b5a338479d3452c05c8e57207aed45406e2585c39c3452c0eb76514f7aed4540da098a7a9c3452c0f1a952697aed4540809312279c3452c0df9a85877aed45407b4908fb9b3452c0ebd275977aed45409301a08a9b3452c0687e90c07aed45401c89867b9b3452c0e5fb98c57aed4540f27fa20d9b3452c0382806ed7aed4540f26899fb9a3452c0df24bcf37aed45404622d9c89a3452c0a99b30067bed454010e1044b9a3452c0ab03c53478ed4540faec2532983452c06323b5f578ed4540
  bbox:
  - -72.8221513
  - 43.8552309
  - -72.8217893
  - 43.8554019
publishable: false
---

# 01001284 — Emerson, Ezekiel, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1.5-story gable-roofed vernacular farmhouse, now aluminum-sided over clapboard, high-style Queen Anne wraparound porch (Section 7).
- 1899 enlargement: original 1.5-story block perpendicular to road, two-story one-bay-deep ells on both eaves facades, shed wing rear; six-bay porch wraps front gable + southeast eaves.
- Horse shed linked by hyphen, milkhouse and bank barn separate and not modelled. Photos viewed.

## Match decision

weak polygon-assumptive: 67223a2b (315m2) is merged house+ells+porch complex inside NRHP polygon; 169m2 h13.8 candidate is bank barn/silo, rejected. Chosen 67223a2b-1974-49af-a25a-3876d921ff5e score 30.0, dist 110.4m,
area 315.4m2, Overture height 7.1, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.82201540377358, 43.85535336226415), never the NRHP point [-72.82196038115995, 43.856393202428585].
Footprint problem: merged/complex footprint; house mass modelled in two sub-blocks inside footprint, barn/milkhouse excluded, flagged assumptive.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.4m/ridge 6.2m from 1.5 stories + ells; Overture height 7.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.00/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Queen Anne wraparound porch (photo 3) collapses to a thin slab on sticks with no columns/railing/turned work, and the 1899 enlargement reads as two separated 1-story gabled blocks rather than 1.5-story block with 2-story ells on both eaves; front gable nearly blank, windows brown.

Stage-5 changes, addressing that discrepancy first: 1.5-story main block and full 2-story ell massing with upper windows, front gable window; wraparound porch rebuilt with sloped roofs, deck, stout columns with capital/base blocks, frieze and railings. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
