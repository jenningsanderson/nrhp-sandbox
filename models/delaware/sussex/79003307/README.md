---
nrhp_ref: '79003307'
name: Indian Mission Church
state: delaware
county: sussex
city: Millsboro
address: Jct. of Rt. 5 and CR 48
gers_id: fd30e443-6c78-4efb-b7f5-30821bedccb7
overture_version: 2
status: held
lon: -75.23449274
lat: 38.67347151
eave_height_m: 4.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003307
anchor:
  lon: -75.23449274
  lat: 38.67347151
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007c18101002cf52c02dd21ff5325643401d6f97a201cf52c0f834272f32564340f4f285da00cf52c02d2e443d33564340e19b018901cf52c033d1d6773456434071cf4e6100cf52c0f009230736564340d591239d01cf52c048ed8f4138564340a57a7c8c03cf52c0eb7afda435564340f331699d02cf52c0eb5223f433564340821a63cc02cf52c0bc7262b433564340d560753f02cf52c0fef15eb5325643407c18101002cf52c02dd21ff532564340
  bbox:
  - -75.2345916
  - 38.6734065
  - -75.2343982
  - 38.6735918
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 29907a9d-62ce-437f-a64f-efed83edde55
  judge_agent: 3f2dda6c-67e9-472d-b7b3-71880cc23fa8
  fix_agent: a6101623-d42a-4164-a1d9-e0c98335a3d1
  rejudge_agent: 9d6b4aae-b04b-4cb7-b295-c874ba56c193
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003307 — Indian Mission Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge. Status held (unjudged).

## Evidence

Text Sec.7 (Nanticoke inventory item 1): 'wood frame, clapboard-covered, gothic style' church; 'The gable front has a large lancet window with intersecting tracery. The main entrance is through the base of a two-story, hipped-roof tower with a bracket cornice. The double door and window above form a lancet opening with y-tracery. Side windows are simple lancets. All windows have stained glass borders with textured glass center panes.' Photos PDF not digitized (placeholder); one photo embedded in Text PDF p.5 (view to northeast) viewed: white clapboard nave, steep dark gable, corner tower with steep hipped/pyramidal roof and cross, louvered upper tower openings, three SE side lancets, large gable-front lancet.

## Match decision

Top candidate chosen: exact Overture name 'Indian Mission Church', score 48.0, dist 17.0 m, area 170.0 m2; next candidates score 0 at >210 m. Footprint in nave frame (u NE 40deg) reads nave u-3.7..9.9 x v-0.9..9.0 with tower block u-4.9..2.0 x v-6.5..1.4 attached at the SW/SE corner, matching the photo.
Chosen GERS fd30e443-6c78-4efb-b7f5-30821bedccb7 v2, score 48.0, dist 17.0 m, area 170.0 m2, Overture height 2.6746604442596436, name 'Indian Mission Church', evidence ['dist 17.0m', "name-sim 1.00 'Indian Mission Church'"]. NRHP point [-75.23435915899995, 38.67371678200004] (never the anchor). Anchor = footprint ring vertex-mean (-75.23449274, 38.67347151), unverified. No Mapillary used; NPS text/photo sufficient.

## Model / stages / heights

White clapboard Gothic nave (eave 4.2, ridge 8.0) with large SW gable lancet, three lancets each long side, rear lancet; two-story SE corner tower to 8.2 with bracket-cornice band, steep pyramid/hip roof to 11.2, cross finial, double door + lancet above on SE tower face, louvered upper openings.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Materials/refinement: palette/texture (clapboard), trim bands, cornices/chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 4.2 m, total 11.4 m. Nave eave 4.2/ridge 8.0 m, tower roof apex 11.2 m (total 11.4 with cross) from Text p.5 photo proportions (two-story tower above nave ridge); Overture height 2.67 m rejected.

## Uncertainties

NW side and NE rear lancets inferred from documented side-window rhythm; tower roof read as steep pyramid from photo (text says hipped); heights from photo proportions, Overture height 2.67 m not usable as total.

## Stage-5 fix (2026-12-30)
Judge largest discrepancy addressed: tower shrunk from 6.9x7.9 m merged-footprint block to narrow 3.6 m-square corner tower (u-4.8..-1.2, v-4.4..-0.8) per Text p.5 photo, pyramid roof/cross/bracket band/steps recentred, gable-front lancet centred on full nave width, SE side lancets no longer clipped, louvers pointed and accent darkened from blue to dark stained-glass tone. Excess merged footprint SE of tower not modelled as tower (flagged in sculpt.py). Regression check: window regularity/silhouette (cross finial, steep gable) unchanged. Render viewed: narrow tower, door+lancet+louver stack and three side lancets read correctly. `rounds/stage-5.gltf` = candidate.

## Judge reviews

Final scores: 3.0/3.5/3.5/4.0/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Tower volume is far too wide/deep versus the narrow corner tower in the Text p.5 photo, swallowing the nave front and clipping a side lancet.
footprintProblem: merged

Identity: high for site/building (exact Overture name 'Indian Mission Church', 17 m), but footprint split is not credible as nave+tower alone. Justification: steep nave gable, large lancets, hipped tower roof, cross, bracket band and white clapboard/dark roof read correctly; however tower block (about 6.9x7.9 m against 9.9 m nave width) dominates unlike photo, louver/tracery are crude blue X forms, and one side lancet is partly buried. Regularity otherwise acceptable, no statue/spire confusion (cross correct). Below pass on footprint fit.

Judge: separate critical judge J6, did not sculpt. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Compared candidate render with cached nomination text/photos.

Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged footprint's excess SE lobe remains unbuilt/unexplained in the model, so the building does not fill its rooted footprint outline.
footprintProblem: merged
Justification: Stage-5 fix verified in render (candidate = stage-5): tower is now a narrow corner tower vs the prior 6.9x7.9 m block, pyramid roof/cross/bracket band/door+lancet+louver stack recentred, three SE side lancets read, gable-front lancet centred, accent darkened; no regression in steep gable, cross finial or window regularity. Massing/openings/features/materials all 3.5 — white clapboard, dark steep roofs and lancets match Text p.5 photo, tracery/louvers remain crude. Footprint fit stays 2.5 (<3 pass bar) because the merged excess footprint SE of the tower is flagged but not modelled, so footprint correspondence is incomplete. Identity: confident, exact Overture name, 17 m.
Re-judge: separate critical judge, did not sculpt/fix. Compared stage-5 render with nomination Text p.5 photo and prior JUDGE.md.
