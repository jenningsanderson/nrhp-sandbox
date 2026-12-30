---
nrhp_ref: 438
name: Wailuku School
state: hawaii
county: Maui
city: Wailuku
address: 355 S. High St.
gers_id: efc669ae-5392-4d92-b28f-a46b46da8175
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity unproven: campus-cluster reassignment, footprint proportions
  conflict with photo; verify before passing'
lon: -156.505251
lat: 20.88512725
eave_height_m: 4.3
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000666.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000666.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000666
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity unproven: campus-cluster reassignment, footprint
    proportions conflict with photo; verify before passing'
  sculptor_agent: 1b6508ac-f0b3-4e9c-bf7a-0af04f91191c
  judge_agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d
  fix_agent: afa0264f-cea8-4f9e-9dec-f6ef815800a5
  rejudge_agent: 59c320d9-0290-41da-8594-38fc6daad973
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.505251
  lat: 20.88512725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c1adbb792a9063c098fa795391e234408bdf14562a9063c0d906ee409de234409ca38e8e2b9063c062a2410a9ee23440d27135b22b9063c0c18d942d92e23440c1adbb792a9063c098fa795391e23440
  bbox:
  - -156.505334
  - 20.88503
  - -156.505168
  - 20.885224
publishable: false
---

# 00000666 - Wailuku School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Section 7 read; Photo viewed (front, 1994). Quotes: "native stone building was built in 1904 in a random ashlar pattern...triangular pieces of stone laid in a zig zag pattern"; "single story with a small basement under the left wing"; "concrete water table which wraps around the building"; "entered by a central flight of stairs leading to a front porch. The porch is outset from the building, is built of stone, and has large openings on both sides"; "description also called for a mansard roof, but was built with a hipped roof"; "only example of a stone school in Maui". Materials: stone walls/foundation, composition shingle, concrete trim.

## Match decision

Nearest 93e3de90 (2.0 m, 161.0 m2, 15.3 x 10.4 m) REJECTED: too small/shallow for the documented six-classroom + library stone school with T-corridor, and its rotated rectangle sits SW in a cluster of campus buildings. Reassigned to efc669ae (12.4 m, 314.3 m2, 20.2 x 15.6 m, long axis ~85 deg N-S): depth fits classrooms around a corridor, long axis parallel to High St with front facing east toward the street, easternmost of the cluster (closest to High St frontage), area consistent with photo wing span. 9ce826b2 (8.8 m, 22.8 x 10.1 m, exactly N-S) rejected as a shallower, grid-aligned classroom block; 3fc5520d (67.6 m2) is a small ancillary building. FLAGGED: campus-cluster reassignment, judge should scrutinize identity.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, vents/columns/steps, palette.

## Palette / heights

Eave 4.3 m, total 6.7 m (evidence in sculpt.py/README above;
Overture height where available noted in match decision).

## Gaps

Identity rests on size/orientation/frontage convergence within a campus cluster (above). Zigzag triangular stonework represented by stone texture only. Porch pediment gable from photo.

## Stage 5 fix round (judge HELD 2.60)

Identity/reassignment flag unchanged (not a geometry fix). Geometry:
total height 6.7 -> 5.35 m very low shallow hip with 1.1 m eaves, porch
pediment lowered (4.35/5.15 m); front wings now five tall windows each
per 1994 photo (was three); wall colour darkened to native stone
(0.30/0.27/0.24, in texture - render.py ignores wall texture) and roof
lightened to composition shingles; token ridge boxes removed; wall
panelization against facet clipping. Zigzag triangular stonework still
texture-only. Saved rounds/stage-5.gltf, re-rendered render.png.
Front-matter verdict/heights left for coordinator/re-judge.

## Judge reviews

# Independent judge review — 00000666 Wailuku School

Judge agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d (independent judge, did not sculpt; Maui tranche A)
Evidence judged: README.md, sculpt.py, render.png, nomination Section 7 and photos from cache where digitized (see per-building notes). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 2.5/2.5/3.0/2.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Unproven campus-cluster reassignment with proportions at odds with the photo: chosen footprint is 20.2 x 15.6 m (1.3:1) for a building photographed as a long, low, wide-winged school, and the model then gives each front wing only three windows where the photo shows five tall windows on the visible left wing.

## Per-category justification

- Massing/roof 2.5/5: Single-storey stone block with outset central porch and pediment is the right idea, but the hip roof (4.3 m eave to 6.7 m, inset 7.4) is a tall steep pyramid dominating the model; photo roof is a very low, shallow hip with wide eaves barely rising above the porch pediment. Model depth makes it read as a near-square pavilion, not a long school.
- Openings/bays 2.5/5: Three tall windows per front wing versus five evenly spaced tall windows visible on the left wing in the 1994 front photo (right wing partly obscured, presumably symmetric). Rear/side counts invented-regular; render windows show bow-tie/triangular artifacts and several are clipped by wall facets.
- Features 3.0/5: Outset stone porch with large side openings, vertical concrete entrance bands, water table, cornerstone block and central steps all present and text-based. Porch pediment sits too low/forward and porch reads as a small gabled vestibule rather than the broad open portico in the photo; basement under left wing not legible.
- Materials/color 2.5/5: Walls render pale uniform tan, not the dark mottled native stone in the photo; triangular zigzag ashlar (the building's distinguishing pattern) is absent beyond a generic stone texture. Roof too dark and heavy for composition shingles in photo.
- Footprint fit 2.5/5: REASSIGNMENT FLAGGED AND NOT PROVEN. Rejecting the nearest footprint (2.0 m) for size is arguable for six classrooms + library + T-corridor, but the chosen 20.2 x 15.6 m rectangle's proportions conflict with the photographed long facade, porch protrudes beyond the footprint, and no address/name/frontage evidence independently confirms this cluster building is the 1904 stone school. Identity must be verified (e.g. imagery/footprint-vs-photo span) before this can pass; footprint fit below bar on identity uncertainty alone.

## Regression / detail pass
- Window regularity: checked against text/photo bay rhythms above; invented-regular rear/side fenestration and triangular/bow-tie window and wall-facet artifacts in render.png are defects, not detail.
- Silhouette details: roof form, porch/portico, gables, louvers/vents and steps checked against Section 7/photos above; no statues/finials/signage documented for this building.
- Identity/match: see footprint-fit justification above, including reassignment and Lahaina-fire flags where applicable.
- No sculpt.py/README/index edited by judge; stage-3 candidate judged unchanged.


## Re-judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-judged: JUDGE.md initial scores, README.md incl. stage-5 note, sculpt.py, new render.png; nomination text/photos as cited in initial review (digitized/text-only/not-digitized status unchanged). Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Re-judge scores: 3.0/3.0/3.0/2.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Unproven campus-cluster reassignment unchanged, and render still shows a dominant near-square hip pyramid with pale walls instead of dark mottled native stone.

Massing/roof 3.0: total lowered to 5.35 m shallow hip with 1.1 m eaves in code, but depth/proportions still read as pavilion not long school. Openings 3.0: five tall windows per front wing now coded per 1994 photo, but render windows are bow-tie/clipped and rhythm is not legible. Features 3.0: outset porch, pediment lowered, steps/water table present; porch still small vestibule-like. Materials 2.5: dark stone colour is in sculpt.py yet render.png walls remain pale uniform tan and zigzag triangular stonework is texture-only/absent. Footprint 2.5: identity/reassignment still not independently proven.

Regression check vs stage 3: No regression vs stage 3 (roof lower, window count corrected, ridge tokens removed), but identity, materials-in-render and window artifacts remain binding.
