---
nrhp_ref: '11000512'
name: David S. Baker Estate
state: rhode-island
county: Washington
city: North Kingstown
address: 51 & 67 Prospect Ave.
gers_id: d2127561-bba6-49a9-ac4b-cd40543ff0fb
overture_version: 1
gers_id_secondary: 2f875519-8944-48aa-a37e-460f45039e5e
overture_version_secondary: 1
status: held
held_reason: reassigned pair at published estate coordinates (NRHP point ~1.1km off
  in Wickford Cove); identity provisional
lon: -71.45316614
lat: 41.56492517
eave_height_m: 7.2
total_height_m: 15.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000512
sculpt: sculpt.py
anchor:
  lon: -71.45316614
  lat: 41.56492517
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000b93c3146ffdc51c0d90759164cc844408f47bab0ffdc51c01a25f95b4cc844401ed48f97ffdc51c0fc3960b24cc84440463360da01dd51c0737e2f2a4ec84440b8a68af301dd51c026299fd44dc8444028e66a7503dd51c0fbeb70cf4ec8444022e17b7f03dd51c0907d35ac4ec844404b2f7b2304dd51c06688be164fc8444045e2d4bd04dd51c0f69095044dc8444034ab2d2b03dd51c0fd5305fe4bc84440abad7da603dd51c0cea78e554ac844400bbf8a4201dd51c03aeeefc748c844407c04a33701dd51c07cf7223548c8444094a531b500dd51c0c36169e047c8444024edeb6500dd51c0cff57d3848c84440b93c3146ffdc51c0d90759164cc84440
  bbox:
  - -71.4534144
  - 41.5646935
  - -71.4528405
  - 41.5652716
publishable: false
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: reassigned pair at published estate coordinates (NRHP point ~1.1km
    off in Wickford Cove); identity provisional
  sculptor_agent: 039833b5-dffa-4420-9a94-be4f2a0ec7d1
  judge_agent: 8b92961b-60cf-4937-ada9-0eb31a838951
  fix_agent: 09b884bb-2a80-4374-8e90-85e88fd4f3ac
  rejudge_agent: 4984fe60-56ae-4df4-ab4d-040ba17aaf12
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000512 — David S. Baker Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Pair of adjacent houses west side of Prospect Ave: 51 Prospect (1883) 1.5-storey clapboard cottage, mansard roof, veranda wrapping almost completely around, 3 bays front/4 side, five gable dormers front+rear and four each side, two internal brick chimneys, bracketed cornice (Section 7).
- 67 Prospect (1885-88, enlarged by 1895) large 2.5-storey clapboard Second Empire mansion, 3.5-storey tower with front doorway/vestibule centre of 3-bay east front, front veranda, south 2-storey hip-roof wing, rear 2-storey hip wing, mansard with bracketed dormers, deep bracketed cornices, 2/2 sash (Section 7; photo 9/10 southerly/northerly views).
- Photos in Text PDF viewed: 67 Prospect white clapboard, square veranda posts, tower dormers, tall brick chimneys; 51 is the smaller northern house. Barn behind 51 not modelled.

## Match decision

REASSIGNED pair: candidates list empty and NRHP point (-71.439487,41.567417) is ~1.1km east in Wickford Cove with no building within 285m. Pair identified at published estate coordinates 41.56500,-71.45306 (Wikipedia, from NRHP data) on west side of Prospect Ave: south/larger d2127561 area 347.6m2 = 67 Prospect, north 2f875519 area 217.4m2 = 51 Prospect, adjacent N-S as described, sizes matching smaller 51 / larger 67. Both houses modelled, anchor vertex-mean of both rings. Identity convergent by address pair/size/order, flagged reassigned.
Chosen GERS d2127561-bba6-49a9-ac4b-cd40543ff0fb (Overture version 1, area 347.6m2, secondary 2f875519-8944-48aa-a37e-460f45039e5e v1 area 217.4m2).
Anchor = footprint ring vertex-mean
(-71.45316614, 41.56492517), never the NRHP point (-71.43948742799995, 41.56741735800006).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; 51 eave 4.2m/mansard 7.8m; 67 eave 7.2m/mansard 10.6m/tower 15.1m from 1.5/2.5/3.5 storeys in photos; Overture ML heights 6.07/8.32m are roof-mean under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.
Complexes model the matched/principal building only, rest flagged above.

## Stage-5 fix (2026-12-31)

Judge fixes applied: both roofs rebuilt as mansards (steep lower slope, shallow upper, bracketed cornice bands/brackets), 67 tower raised to a clear 3.5-storey read with mansard cap; legible 2/2 sash on all elevations (51: 3-bay front/4-bay sides; 67: 3-bay front flanking tower-centred doorway); documented dormer counts evenly spaced (51: five front/rear, four each side); 51 wraparound veranda and 67 front veranda modelled as roofed post-and-beam structures attached to the walls; brick chimneys/foundations, white trim contrast, explicit white-clapboard wall base colour; walls/roofs segmented and openings offset proud so rhythms read. Evidence note: the 67 nomination photo shows a shallower mansard than a textbook Second Empire profile, so the lower slope is steep but not vertical, per Section 7 + photo rather than the fix applied blindly.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-5.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Judge reviews

# 11000512 — David S. Baker Estate — Independent Judge

Final scores: 3/2/2.5/3/3.5 = 2.80
Verdict: HELD
Largest discrepancy: Both estate houses are present but read as blank-walled blocks under flattened hip roofs, losing the mansard profiles, bracketed dormers and wraparound/front verandas that define 51 and 67 Prospect in the nomination photos.
footprintProblem: one-of-several

Independent critical judge (did not sculpt this model). Compared `render.png`
against nomination Section 7 text and the main exterior photo(s) in the
evidence cache, with the README match decision/identity flags noted.

## Justification

- Massing 3: Two adjacent houses of contrasting size are present (smaller 51 Prospect, larger 67 Prospect with tower), matching Section 7's pair on the west side of Prospect Ave, but the 67 tower is squat, its south/rear hip wings merge into one slab mass, and neither mansard reads as a steep Second Empire/Italianate mansard in the render.
- Openings 2: Section 7 and photos 9/10 show regular 2/2 sash in 3-bay fronts (51: 3 bays front/4 side) and dormer rows (51: five gable dormers front+rear, four each side); the render shows essentially blank walls with no legible sash rhythm on either house.
- Features 2.5: Chimneys and some dormer blocks exist, but 51's veranda wrapping almost completely around and 67's front veranda on square posts barely read (a small post fragment at 67, floating posts at 51), and bracketed cornices/dormer brackets are absent.
- Materials 3: Pale clapboard-colour walls and dark roofs match the white weatherboard/asphalt of the photos, but with no clapboard texture, trim contrast or brick chimney colour distinction beyond dark blocks.
- Footprint 3.5: Identity is provisional/reassignment-convergent (NRHP point ~1.1 km east in Wickford Cove; pair identified by address pair, N-S order and relative size, per README) — flagged, not penalised beyond this; both houses are modelled, so this is one-of-several (barn behind 51 omitted) rather than a wrong footprint, and the two outlines fit the documented pair.

## Regression / detail pass

No over-complication of ornament; the opposite — regular sash/dormer rhythms documented as uniform are rendered irregular-to-absent, and dormer blocks on 51 are jumbled rather than evenly spaced. Silhouette error: mansard roofs flattened into hip-like slabs, so the Second Empire silhouette is lost. Triangulation diagonals across walls are a render artifact but compound the blank-wall reading.

## Concrete fixes

1. Rebuild both roofs as true steep mansards with a distinct lower slope, upper slope and bracketed cornice line; raise 67's tower to a clear 3.5-storey read above the mansard.
2. Add legible regular sash: 51 at 3 bays front/4 side, 67 at 3-bay east front with tower-centred doorway, 2/2 proportions, on all elevations.
3. Model 51's wraparound veranda and 67's front veranda as roofed post-and-beam structures attached to the walls (no floating posts), with the documented dormer counts evenly spaced.
4. Give chimneys brick colour and trim/veranda posts white contrast against the clapboard.

## Independent re-judge — stage-5

Re-judge scores: 3.5/4/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: 67 Prospect's tower is exaggerated into a tall front-centre block and its south wing keeps a plain hip-slab roof, where the nomination photos show a modest mansard-capped tower and mansard dormers.
footprintProblem: one-of-several

Justification: Massing 3.5: both houses present at contrasting scale with 51's mansard and wraparound veranda and 67's tower/veranda now legible (Section 7 pair, photos 34/32), but 67's tower is over-tall/wide against photo 34 and its wing roof is a hip slab, not a steep mansard. Openings 4: regular 2/2 sash and evenly spaced dormers (51 five across the front) replace stage-3's blank walls. Features 3.5: roofed verandas attached on posts, brick chimneys and cornice bands implemented; bracket detail is faint and the tower cap is a plain pyramid. Materials 3.5: white clapboard, dark roofs and red-brick chimneys match photos, though the red foundation stripe is undocumented. Footprint 3.5: reassigned pair identified by address pair/N-S order/size (NRHP point ~1.1 km east in Wickford Cove) — identity flagged; barn behind 51 omitted, hence one-of-several. No regression vs stage-3 (2.80); mansard/veranda fixes landed, tower proportion is the remaining overstatement. Candidate hash verified equal to rounds/stage-5.gltf (md5 match) by the re-judge; render.png compared with nomination Section 7 and main exterior photo(s) in the evidence cache. Independent re-judge did not sculpt or fix this model.
