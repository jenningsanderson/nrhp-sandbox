---
nrhp_ref: '86002972'
name: First National Bank of Seaford
state: delaware
county: sussex
city: Seaford
address: 118 Pine St.
gers_id: de246666-ea92-4f55-9d63-f1202db5acdf
overture_version: 2
status: held
lon: -75.612095475
lat: 38.641965524999996
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002972.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002972.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002972
anchor:
  lon: -75.612095475
  lat: 38.641965524999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000b982b7512ee752c0011eac5a2d5243403b8c497f2fe752c0796eebb82b524340adc090d52de752c08ce54cc928524340e335afea2ce752c08b83f00d2a5243409093782f2de752c0d80693872a5243401f9617aa2ce752c0c0aa1f402b5243400dfd135c2ce752c067ef8cb62a5243408ad9dce22be752c019dc7b5d2b5243408a66af882be752c0386bf0be2a52434073277dc62ae752c043e55fcb2b524340cc6fe2f52ae752c066bb421f2c52434008eaef002ae752c0b35252712d524340a235502a2be752c0a6cc727e2f52434066b8a6e52ce752c0a7be3d192d524340f5ceb2382de752c0d1f533ab2d524340b3f391ef2de752c03cf4ddad2c524340b982b7512ee752c0011eac5a2d524340
  bbox:
  - -75.612274
  - 38.6418697
  - -75.6119387
  - 38.6420744
publishable: false
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c8933a37-5816-42f2-8fb5-244dc90ef888
  judge_agent: cd9aa44a-f7da-46f0-830a-2b9b51e9172a
  fix_agent: 53930a0e-a005-4d96-916d-1d2690e7c1e4
  rejudge_agent: af88a8d6-4a4d-447d-92ba-069531a4882a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002972 — First National Bank of Seaford

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text description + Photo 1 viewed (view from southeast). 1868 five-bay two-story rectangular center-hall brick Italianate bank, two interior end chimneys at each side, rear two-story frame addition shingled on second story, low hip-roofed dormers front and rear, brackets at roof line of main part and rear addition, four-over-four sash regularly spaced with plain marble lintels and panelled wood shutters, recessed doorway with double panelled door and transom.

## Match decision

Top candidate chosen (score 90.0, point-in-footprint, 275.3 m2) but footprint is MERGED: outline decomposes into NE block (u-4.3..6.6, v1.3..13.4; NRHP point inside it) + SW block + link, i.e. bank merged with a neighbouring building. Modelled the NE block as the five-bay bank (SE front, 12.1 m wide) with inferred rear frame addition NW; SW block not modelled. Identity confident for NE block; footprint fit partial due to merge.
Chosen GERS de246666-ea92-4f55-9d63-f1202db5acdf v2, score 90.0, dist 0.0 m, area 275.3 m2,
Overture height 4.935817241668701, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.61197315499999, 38.642017062000036] (never the anchor).
Anchor = footprint ring vertex-mean (-75.612095475, 38.641965524999996), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Main block u-4.3..5.8 v1.3..13.4, low hip roof, five-bay SE front, three-bay ends, bracket cornice, marble lintels, white shutters, end chimneys, front/rear hip dormers, rear frame addition.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/brackets/chimneys/dormers as documented; lettering not modelled.

Heights: eave 7.0 m, total 9.2 m. Eave 7.0/hip top 8.6 m, chimneys 9.2 m from Photo 1 proportions (two tall stories, low hip, dormers); Overture height 4.94 m is below eave, not used.
Uncertainties: Merged footprint: rear addition position inferred; SW merged block excluded. Anchor is merged-ring vertex-mean, unverified, offset from bank block.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Stage-5 fix (2026-12-30): inferred rear frame addition volume removed - it sat entirely outside the merged footprint outline (outline extends no further west than u=-4.18 at v3.5..11; addition was u-7.6..-4.3), so its position/size were invention; documented addition is now noted here but not modelled as a volume rather than reinvented elsewhere. Related judge deductions fixed: marble lintels + panelled shutters added to both end elevations (Photo 1 side), dormers rebuilt low hip/pyramid-roofed front+rear (was gable-form), chimneys now two at each end (4 total, was 1 per end). Regression: five-bay front rhythm regular and unchanged, no new complexity. Render checked: addition gone, 4 chimneys, hip dormer + end shutters read. Merged SW-neighbour footprint/anchor caveat unchanged (index/JUDGE untouched).

## Judge reviews

Final scores: 3.5/4.0/3.5/3.5/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Merged footprint: SW neighbour excluded and rear frame addition placed by inference partly outside the outline.
footprintProblem: merged

Scores are massing/openings/features/materials/footprint. Separate critical judge; did not sculpt. Compared README+sculpt.py, fresh render, nomination text and Photo 1 from southeast (cache-S2D).
Justification: Five-bay two-story brick Italianate block with regular 4/4 sash, marble lintels, panelled shutters, bracketed cornice, low hip roof, front/rear dormers and end chimneys reads clearly against the photo; bay rhythm is regular with no regression. Deductions: shutters/lintels only on the front though the photo shows them on the side elevation too, dormers are gable-form rather than low hip-roofed, only two chimneys for 'two at each side', and the rear shingled frame addition is an inferred volume. Brick texture/palette in sculpt.py is right though the isometric renderer ignores wall texture. Footprint fit fails the bar because the outline is merged with a neighbouring SW building and the anchor is the merged-ring mean.
Identity: confident for the NE block — point-in-footprint (score 90) inside that block at 118 Pine St; footprint identity is merged, not wrong-building.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.5/4.0/3.5/2.5 = 3.6
Verdict: HELD
Largest discrepancy: Merged footprint: SW neighbour excluded, anchor is merged-ring mean, and documented rear frame addition is now unmodelled.
footprintProblem: merged
Justification: Stage-5 fixes verified in render+sculpt.py vs Photo 1/text: end-elevation marble lintels/panelled shutters added, dormers rebuilt low hip/pyramid front+rear, four chimneys (two at each end), and the invented rear addition outside the outline removed — no regression, five-bay front rhythm regular and unchanged. Massing held at 3.5 because the documented rear addition is absent (honestly noted, not reinvented); materials brick palette correct though renderer shows flat wall. Footprint fit 2.5 remains below bar, so HELD despite mean 3.6. Identity confident for NE bank block (point-in-footprint, 118 Pine St); merged, not wrong-building.
