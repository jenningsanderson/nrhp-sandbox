---
nrhp_ref: '75000148'
name: Wheelock Law Office
state: vermont
county: Washington
city: Barre City
address: 135 N. Main St.
gers_id: 0f720ddf-a571-4c89-a47b-6467d424f66d
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Rescale to documented
  21.5ft-square plan, two-tier belcast mansard, slender entrance tower with bull's-eye, gable/bull's-eye
  dormers and modillion cornice fix the stage-3 oversize hip-pyramid discrepancy; front elevation reads
  well vs photo with no regression. Still held because the footprint is severely merged (874m2) with inferred
  partition/anchor (footprint fit 2.0) and rear addition is a plain tan block.
lon: -72.50312728461539
lat: 44.198346
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000148
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Rescale to documented
    21.5ft-square plan, two-tier belcast mansard, slender entrance tower with bull's-eye, gable/bull's-eye
    dormers and modillion cornice fix the stage-3 oversize hip-pyramid discrepancy; front elevation reads
    well vs photo with no regression. Still held because the footprint is severely merged (874m2) with
    inferred partition/anchor (footprint fit 2.0) and rear addition is a plain tan block.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: severely merged footprint; internal partition inferred, anchor is merged-footprint
  vertex-mean
sculpt: sculpt.py
anchor:
  lon: -72.50312728461539
  lat: 44.198346
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000ee224c512e2052c01b65fd66621946402d8d04bf322052c029424530691946402d8a6885332052c0ad82bd2e6819464045e33f93332052c0cbf78c446819464080828b15352052c007301b53661946404a41b797342052c05b481ba2651946403d2e05ff362052c01532fc4c62194640a3f611ae362052c0ecccf396611946408b581f6a362052c063a131ee61194640d49d279e332052c0d04f278f5d19464057b08d78322052c02f2a4e5a5d194640ee1fb0172f2052c05d6e30d46119464095ee53fa2e2052c0b64368a961194640ee224c512e2052c01b65fd6662194640
  bbox:
  - -72.5033567
  - 44.1981614
  - -72.502827
  - 44.1985226
publishable: false
---

# 75000148 — Wheelock Law Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.1, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Wheelock Law Office: originally square plan c.21.5ft each elevation on narrow 26.5ft lot, one story with belcast slate mansard roof, slender mansard-roofed two-story entrance tower c.6.5ft square at east corner of south front (nomination description).
- Brick common stretcher bond, rubblestone foundation with granite blocks, elaborate wood modillion cornice, segmental/gable arches, mansard punctuated by gable dormers and bull's-eye dormer front, bull's-eyes on tower.
- Flat-roof one-story rear brick addition masked behind. Modelled at documented scale inside merged footprint.

## Match decision

assumptive within merged footprint: 0f720ddf (874m2) covers Wheelock plus Worthen/Newbury neighbours; documented 21.5ft square modelled at footprint centre-south, flagged. Chosen 0f720ddf-a571-4c89-a47b-6467d424f66d score 37.9, dist 2.1m,
area 874.3m2, Overture height 8.39478874206543, name None,
evidence ['dist 2.1m']. Anchor = footprint ring vertex-mean
(-72.50312728461539, 44.198346), never the NRHP point [-72.50329760099999, 44.198254269000074].
Footprint problem: severely merged footprint; internal partition inferred, anchor is merged-footprint vertex-mean.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/mansard top 7.6m, tower to 9.6m; Overture height 8.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Model rescaled to the documented c.21.5ft-square plan inside the merged footprint instead of filling it; belcast mansard rebuilt in two steep tiers with cap, slender two-story entrance tower with mansard cap and bull's-eye, gable dormers plus front bull's-eye dormer, modillion cornice brackets, regular segmental-arched windows and the flat-roof rear addition. Merged-footprint partition/anchor remain flagged. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 152510, sha256 a8750ee543307e0aecdd13588e1b488d61152ee28a6c96d31d1641eb5419b249.
