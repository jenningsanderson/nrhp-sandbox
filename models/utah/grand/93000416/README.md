---
nrhp_ref: 93000416
name: Star Hall
state: utah
county: grand
city: Moab
address: 159 E. Center St.
gers_id: 68576327-ac01-48bc-892f-089e6352415f
overture_version: 2
status: held
lon: -109.5472884
lat: 38.5738044
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000416
anchor:
  lon: -109.5472884
  lat: 38.5738044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a4fe7a8505635bc085b69c4b71494340a4fe7a8505635bc0834e081d74494340deae97a608635bc0834e081d74494340deae97a608635bc085b69c4b71494340a4fe7a8505635bc085b69c4b71494340
  bbox:
  - -109.547403
  - 38.57377
  - -109.547212
  - 38.573856
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 93000416 — Star Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Star Hall (1905-06), 159 E Center St, Moab. Section 7 + Photos pp.1-2 viewed. Richardsonian Romanesque T-plan hall, narrow gable end south to Center, wide T top rear north, long sides 69.5ft, 21 courses rock-faced ashlar reddish-pink sandstone, main N-S gable + smaller cross-gables lower ridges, pedimented gable ends (south shake/Pabsco tile), wide eaves, round-arched central entrance double doors sidelights/fanlight, paired arched windows flanking, arched side windows, 'STAR HALL' letters (lettering not modelled), 3 steps, water table.

## Match decision

Identity-held: nearest candidate 15.4m score 24.6, 158m2 16.6x9.5m rectangle north of NRHP point converging rear wide T-top (published GPS 38.573854,-109.547186 at its north edge); front stem trace absent/merged southward, Center Street Gym 11fa53dd (741m2 east, named) and Moab City Hall b49f58f1 rejected by name/size. Model T massing rooted in rear trace, front stem modelled south within/just beyond trace. Anchor unverified.
Anchor = footprint ring vertex-mean (-109.5472884, 38.5738044), never the NRHP
point [-109.54727849899996, 38.573630722000075]. Footprint 158.0 m2, dist 15.4 m,
score 24.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.6 m. Eave 5.2/ridge 8.6m from photo proportion (21 sandstone courses); Overture height 5.48m approx. eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Bounding-box slab removed, foundations under T volumes only; front stem still extrapolated 7 m south beyond rear trace and flagged unverified (no full-T footprint in evidence); reddened rock-faced ashlar + course bands, pedimented shake gables, water table, sidelights/fanlight at arched entrance, 3 steps, slim chimneys (three small stacks as photographed). Regression/detail: arched openings/disc window/sign panel retained, regular arch rhythm. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 93000416 Star Hall (Utah, grand)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 3/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint-fit: 2/5

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: The front stem is modelled 7 m south beyond the chosen 158 m2 footprint (walls to V0-7 on a full-bbox slab), so the T-plan's defining half sits outside its trace; the match covers only the rear wide top.
footprintProblem: unsure-match

## Critique

- T massing with narrow south gable, wide rear top, main + cross gables is legible, but roof planes merge crudely, eaves/pedimented gable ends with shake/Pabsco tile are absent, and two large chimneys are invented at this scale.
- Round-arched central double door, paired arched front windows, arched side windows, disc window and blank sign panel are present — the best openings set in Grand — but arches render distorted and sidelights/fanlight, 3 steps detail and water table are token/absent.
- Ashlar texture is present but colour is pale grey-tan, not 21 courses of rock-faced reddish-pink sandstone; 'STAR HALL' panel is a blank dark slab.

## Fix instructions (next round)

- Obtain/verify a footprint covering the full T (front stem + rear top) or flag the stem as extrapolated beyond trace in the model; do not slab the whole bounding box.
- Redden/strengthen rock-faced ashlar, add pedimented gable ends, water table, sidelights/fanlight and correct steps; slim/remove chimneys to photo evidence.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Front stem is still extrapolated ~7 m south beyond the chosen rear-top trace with no full-T footprint in evidence, so footprint fit cannot pass.
footprintProblem: unsure-match

- T massing, arched central entrance with sidelights/fanlight, paired arched front windows, disc window, sign panel, water table, three steps and slim chimneys are present; ashlar is reddened with course bands.
- Arched windows are tall and pointed rather than round-arched, front gable disc is round rather than the photo's semicircular window in a dark shake pediment, and ashlar still reads as horizontal siding bands, not rock-faced courses.

Regression check: Stage-3 to stage-5: improvement (bounding-box slab removed, colour/details added); no regression — regular arch rhythm retained, though arches remain pointed rather than round.
