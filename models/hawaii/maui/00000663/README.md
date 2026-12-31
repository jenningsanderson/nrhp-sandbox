---
nrhp_ref: 435
name: Puunene School
state: hawaii
county: Maui
city: Puunene
address: Jct. of Puunene Ave. and Mokulele Hwy.
gers_id: e4667c22-7cda-4348-baad-8450f99f79e9
status: finished
held_reason: null
lon: -156.44870185000002
lat: 20.862347425000003
eave_height_m: 7.6
total_height_m: 8.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000663.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000663.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000663
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1b6508ac-f0b3-4e9c-bf7a-0af04f91191c
  judge_agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d
  fix_agent: afa0264f-cea8-4f9e-9dec-f6ef815800a5
  rejudge_agent: 59c320d9-0290-41da-8594-38fc6daad973
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.44870185000002
  lat: 20.862347425000003
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002e6a41395b8e63c09637d1f8cfdc344000bdba745d8e63c0d508fd4cbddc3440b96fb54e5c8e63c062dc0da2b5dc3440e71c3c135a8e63c0f98b344cc8dc34402e6a41395b8e63c09637d1f8cfdc3440
  bbox:
  - -156.4489082
  - 20.8621465
  - -156.4484955
  - 20.8625484
publishable: true
---

# 00000663 - Puunene School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Section 7 read; Photos viewed (front 1994, front 1981, interior staircase). Quotes: "two story concrete building was constructed in 1922"; "entered by a short flight of steps which lead to a small portico supported by two free standing Tuscan columns"; "front facade rhythm is A/A/B/C/B/A/A. The A bays have three double windows per floor. The B bay has two narrow ones. The C bay corresponds to the portico. Above the portico are four narrow windows"; "nineteen classrooms located on two floors"; "All of the original windows have been removed and replaced with jalousies. A concrete fire stair has been added to both ends". Materials: concrete walls/foundation, asphalt shingles, Classical Revival.

## Match decision

Chosen e4667c22 (17.0 m, polygon-overlap 1.00, 828.4 m2, 42.4 x 19.5 m rectangle at 48 deg). Second in-polygon candidate 75034af3 (17.2 m, 411.3 m2, 34.8 x 11.8 m) rejected as the main school: at two floors it gives ~822 m2 for 19 classrooms + 2 offices + corridors, while e4667c22 gives ~1,657 m2, and its 19.5 m depth fits classrooms either side of a central corridor. The 75034af3 rectangle is treated as another campus building (nomination notes non-included wood buildings behind). 14203993 (11,148 m2) is a merged/oversize footprint, rejected.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, vents/columns/steps, palette.

## Palette / heights

Eave 7.6 m, total 9.4 m (evidence in sculpt.py/README above;
Overture height where available noted in match decision).

## Gaps

Roof form from photos (low hip, wide eaves) - text does not describe it. Fire-stair boxes approximate the added end stairs. Jalousie slats not individually modelled.

## Stage 5 fix round (judge HELD 3.10)

Addressed largest discrepancy (roof silhouette): total height 9.4 -> 8.25 m
near-flat low hip with 1.3 m eaves; hipped portico roof replaced by flat
slab + fascia; roof lightened, wall texture ashlar -> smooth concrete
(stucco); front windows widened to jalousie bands (A 1.32 m, B 0.98 m);
solid fire-stair towers replaced by open landing slabs/rails/posts per
1981 photo; wall panelization (<=2.6 m) so no blank triangular facet hides
the right A/B bays. Saved rounds/stage-5.gltf, re-rendered render.png.
Front-matter verdict/heights left for coordinator/re-judge.

## Judge reviews

# Independent judge review — 00000663 Puunene School

Judge agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d (independent judge, did not sculpt; Maui tranche A)
Evidence judged: README.md, sculpt.py, render.png, nomination Section 7 and photos from cache where digitized (see per-building notes). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 2.5/3.0/3.0/3.0/4.0 = 3.10
Verdict: HELD
Largest discrepancy: Roof silhouette: model is a tall, steep, dark hip (7.6 m eave to 9.4 m) whereas both nomination photos show a near-flat, very low hip with deep wide eaves and a flat portico slab; the render's right-hand front bays are also obscured by a blank triangular wall facet.

## Per-category justification

- Massing/roof 2.5/5: Two-storey long concrete block and central portico are right in plan, but roof pitch/height and the hipped portico roof contradict the photos (low/flat roof, wide eaves, flat portico). Eave overhang 0.7 m is too small.
- Openings/bays 3.0/5: Code correctly implements A/A/B/C/B/A/A (three per A bay, two narrow per B bay, four narrow above portico), a genuine strength. But modelled windows are narrow dark slots versus the wide jalousie bands in photos, rear/end fenestration is invented-regular, and in render.png the right A/B bays are hidden behind a blank triangular facet, breaking the documented rhythm as delivered.
- Features 3.0/5: Pilasters, two Tuscan columns, steps, cornice/floor bands present. Fire stairs are solid full-height boxes at both ends; the 1981 photo shows an open balcony-like stair, partially obscuring pilasters, not a solid tower. Portico is too low/small and roofed wrongly.
- Materials/color 3.0/5: Tan concrete plausible; 'ashlar' texture is wrong for smooth concrete, roof far too dark/heavy versus photos, jalousie character absent.
- Footprint fit 4.0/5: Walls exactly fill the 42.4 x 19.5 m chosen rectangle; size/depth argument over the smaller in-polygon candidate (19 classrooms, central corridor) is convincing. Portico/fire-stair protrusions beyond footprint are documented features. Identity plausible.

## Regression / detail pass
- Window regularity: checked against text/photo bay rhythms above; invented-regular rear/side fenestration and triangular/bow-tie window and wall-facet artifacts in render.png are defects, not detail.
- Silhouette details: roof form, porch/portico, gables, louvers/vents and steps checked against Section 7/photos above; no statues/finials/signage documented for this building.
- Identity/match: see footprint-fit justification above, including reassignment and Lahaina-fire flags where applicable.
- No sculpt.py/README/index edited by judge; stage-3 candidate judged unchanged.


## Re-judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-judged: JUDGE.md initial scores, README.md incl. stage-5 note, sculpt.py, new render.png; nomination text/photos as cited in initial review (digitized/text-only/not-digitized status unchanged). Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Re-judge scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Roof plane still reads broad/heavy in render and end fire-stair assemblies are messy, though silhouette now matches photos far better.

Massing/roof 3.5: total 8.25 m near-flat low hip, 1.3 m eaves and flat portico slab replace steep hip/hipped portico. Openings 3.5: A/A/B/C/B/A/A rhythm now legible on both front halves with wider jalousie bands; rear/end fenestration remains invented-regular. Features 3.5: open landing/rail fire stairs, pilasters, Tuscan columns, steps present; portico still small. Materials 3.5: smooth stucco concrete and lightened roof. Footprint 4.0: unchanged, walls fill chosen rectangle, protrusions documented.

Regression check vs stage 3: No regression vs stage 3: blank triangular facet hiding right A/B bays is gone in render.png, roof/portico/stairs improved, no documented feature lost.
