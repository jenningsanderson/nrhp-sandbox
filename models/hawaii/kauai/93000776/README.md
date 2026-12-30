---
nrhp_ref: 93000776
name: Kong Lung Store
state: hawaii
county: Kauai
city: Kilauea
address: W. side of Lighthouse Rd., about .5 mi N. of HI 56.
gers_id: 20dacb26-d827-4290-9c80-2df18df6c989
status: finished
held_reason: null
lon: -159.40667340000002
lat: 22.21216935714286
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000776.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000776.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000776
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: a570287c-9c84-4002-8a5a-a0f400d3b173
  judge_agent: 285a1c70-6c1e-4d53-8ab8-94f674fa5657
  fix_agent: 6bd9bf3e-4ebf-4890-83a9-76bdae3835a3
  rejudge_agent: c95a77e2-03e5-46f1-bfcf-323128fda8f5
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.40667340000002
  lat: 22.21216935714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000f2cf0ce203ed63c0bd1704fb54363640c864ccb804ed63c053b538be513636403c00982104ed63c08fde15664636364049f6083503ed63c0ed2296de48363640d20ac2cb02ed63c0ba72ac414e363640accabe2b02ed63c0571e49ee5536364090018f5e03ed63c0b49e10f05a363640f2cf0ce203ed63c0bd1704fb54363640
  bbox:
  - -159.4068264
  - 22.2120117
  - -159.406515
  - 22.2123251
publishable: true
---

# 93000776 - Kong Lung Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix =
candidate; stage 4 was the independent judging round, JUDGE.md). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here.

## Evidence (nomination Section 7, read; Photo p.1, viewed)

- "constructed ca. 1941... The building measures 117' x 67' [35.7 x 20.4 m] and is said to have cost $10,000"
- "constructed of field stone up to the lower portion of the gable. The upper section is built of wood and has five ventilating jalousie windows at each end. The roof is of 4' x 8' sheets of corrugated fiberglass(?)"
- "The front elevation is of five bays. The two end bays step forward, while the central three are an inset lanai. The lanai has three stone piers which help to support the roof. Entrance to the store is through two screen doors"
- "two picture windows on the front elevation were replaced by long bay windows, with an additional bay window added on the left side"; loft over right (flower shop) section; interior open to roof trusses.
- Photo p.1: very long low store front, broad light roof plane, sign band, bay windows at ends, inset lanai center, parking in front (east/Lighthouse Rd side).

## Match decision - explicit rejection + reassignment

Nearest candidate `068714e5` (3.6 m, 463.0 m2) **rejected**: its min-rect is 23.8 x 20.1 m - 23.8 m is far short of the documented 117 ft (35.7 m) front. Reassigned to second candidate `20dacb26` (17.0 m, 586.2 m2): min-rect 35.2 x 24.1 m, the 35.2 m length matching 117 ft closely, area closer to the 117x67 ft gross, and east toward Lighthouse Rd frontage/parking in the photo. Size convergence outweighs the 13 m extra point distance. Footprint is an irregular heptagon (likely merged/angled rear additions), so depth modelled ~17 m + rear lean-to in the SW tail rather than full 20.4 m; flagged held.

## Stages

1. Massing: long stone body, end bays stepping forward, inset lanai slab, rear lean-to, gable roof along the 35 m front.
2. Openings/features: three stone lanai piers, two screen doors, storefront windows, long bay windows on end bays + added left-side bay window, end/back windows.
3. Materials/refinement: wood upper gables with five jalousie vents at each end, sign band, slab edge, roof seams.
4. Independent judge (285a1c70): 3.5/3/3.5/4/3 = 3.40 HELD - bay windows solid black slabs, storefront heads irregular, cream gable panels, modelled depth short of documented 67 ft. See JUDGE.md.
5. Fix round: end-bay and left-side bay windows rebuilt as white-framed (trim) projecting glass bays - front/side glass, corner posts, three front mullions, transom rail, sill and head cornice (Photo p.1); all storefront door/window heads aligned at 2.85 m, uniformly below the 3.05-3.45 m sign band (sills 0.52 m); gable panels dark wood-tone (accent; the 4-material palette has no separate wood mat) with enlarged white-framed jalousie vents (0.72 x 1.15 m, five per end kept, slatted); rear lean-to pulled clear of the left-side bay window so it reads as in the photo. Massing, piers, five-bay/lanai composition unchanged. Candidate = stage 5, awaiting re-judge.

## Depth reconciliation (judge fix 2)

Documented 117 x 67 ft (35.7 x 20.4 m); modelled main body 32.2 m long x
17.2 m deep (front v=-9.6 to rear v=7.6) plus rear lean-to into the SW
footprint tail. The reassigned footprint itself does not allow a 20.4 m
rectangular depth: in the model's u/v frame its straight front edge sits
at v=-9.4..-9.8 and its rear edge at v=7.5 (NE corner) to 8.1, i.e. the
footprint is only ~17.1-17.7 m deep over the NE two-thirds; the extra
depth exists only as the irregular diagonal SW tail (reaching v=14.5 at a
single vertex, u=-6.4), consistent with a merged rear addition rather than
the 1941 rectangle. Deepening the main body to 20.4 m would push the rear
wall ~2.7 m outside the footprint along most of its length, worsening
footprint fit to chase a dimension the footprint contradicts; the 67 ft
presumably includes rear additions the merged footprint only partly
captures. Depth therefore left at the footprint-supported 17.2 m + lean-to,
explicitly reconciled here rather than modelled outside the footprint.

## Palette / heights

Field-stone walls, light corrugated fiberglass roof, dark wood-tone gable panels (accent approx.), white/cream bay-window and vent framing (trim), dark glass/screen accent. Eave 3.6 m, ridge 6.4 m (Photo p.1 proportion, cars as scale; no Overture height).

## Gaps

- Reassignment rests on size convergence (above); footprint irregular/merged, modelled depth short of 67 ft (reconciled above).
- Sign lettering not modelled (band only); jalousie slats approximated as vent panels; loft/interior not modelled; unseen rear elevation inferred.

## Judge reviews

# Judge — 93000776

Sculptor: a570287c-9c84-4002-8a5a-a0f400d3b173
Judge agent: 285a1c70-6c1e-4d53-8ab8-94f674fa5657 (independent)
Method: Section 7 read first from cached nomination text, nomination photos viewed, candidate.gltf rendered with pipeline/render_gltf_png.py plus an opposite isometric view, footprint fit checked against kauai-work/candidates.json, wall texture extracted (render tool ignores textures and shows walls beige — not scored as beige), README claims checked last. No OSM Overpass used.
Pages: Text Section 7 (form p.3); Photo p.1 (long store front, light roof plane, inset lanai, bay windows at end bays, sign band).

Assessment: Very long single-story stone store under a broad light gable roof, five-bay front with end bays stepping forward, inset central lanai on three stone piers, two screen doors, sign band, wood upper gables with five jalousie vents at each end (verified in geometry; partly occluded in render) — the documented composition is all present. Stone texture and light corrugated roof match. Shortfalls: end-bay bay windows are solid black slabs (3.4 m wide, no white framing or glass subdivision as in photo), storefront openings read as irregular dark rectangles against the lanai, gable panels are cream trim rather than wood, and modelled depth (~17 m + lean-to) falls short of the documented 67 ft (20.4 m). Footprint 20dacb26 bounds/extent exceed the model in places and the heptagon is irregular/merged.

Regression/detail: Lanai piers/bays correct in count (three piers, five bays, end bays forward); jalousie vents correct in count (five per end) but small and low-contrast; window regularity poor on the front (black slabs vs framed glass); stone material present; silhouette long/low gable correct, though roof plane dominates more than in photo.

Final scores: 3.5/3/3.5/4/3 = 3.40
Largest discrepancy: Bay windows as unframed solid-black slabs and modelled depth short of the documented 117 x 67 ft, despite length matching.
Identity: Reassignment accepted as probable. Rejecting nearest 068714e5 (23.8 m min-rect length, far short of 117 ft/35.7 m) for 20dacb26 (35.2 m length, 17.0 m from point) is sound size convergence; a 117-ft store cannot be the 23.8-m building. Identity is stronger than the Kolo Rd pair, but footprint is irregular/merged so fit, not identity, is the weak point.
Verdict: **HELD**
Fix instructions: (1) Rebuild end-bay (and left-side) bay windows as white-framed projecting glass bays with mullions, not solid accent slabs; align storefront door/window heads uniformly below the sign band. (2) Deepen body toward documented 20.4 m where the footprint allows, or explicitly reconcile the 17 m depth against the heptagon in README. (3) Wood-tone gable panels and larger, higher-contrast jalousie vents. Re-judge after fix; massing/materials need no change.

---

## Re-judge (stage 5)

Re-judge agent: c95a77e2-03e5-46f1-bfcf-323128fda8f5 (independent; not sculptor a570287c, judge 285a1c70, or fixer 6bd9bf3e)
Method: JUDGE.md/README read, Section 7 (form p.3) and Photo p.1 re-read/viewed, candidate.gltf (= rounds/stage-5.gltf, byte-identical) rendered with pipeline/render_gltf_png.py plus custom front/end views, compared with photo and rounds/stage-3.gltf, footprint WKB transformed into the model u/v frame, wall texture extracted (render tool shows walls beige; actual texture is dark brown block/stone pattern). No OSM Overpass used.

Assessment: All three fix items are present in geometry. End-bay and left-side bay windows are now projecting white/cream-framed glass bays with corner posts, three front mullions, transom rail, sill and head cornice, reading against Photo p.1 instead of stage-3's solid black slabs; storefront door/window heads align at 2.85 m below the 3.05–3.45 m sign band. Depth is explicitly reconciled in README: footprint front edge sits at v≈-9.5 and rear at v≈7.5–8.1 over the NE two-thirds, so the 17.2 m modelled depth follows the footprint and deepening to the documented 20.4 m would push the rear wall outside it. Gable panels are now dark (accent) rather than cream, with five enlarged white-framed jalousie vents per end, though the panel protrudes slightly as a near-black plaque rather than flush wood infill. Five-bay front, forward end bays, inset lanai on three stone piers, two screen doors, sign band, long low light gable roof and stone walls all match Section 7/photo. Remaining shortfalls: lanai glazing is sparse (two windows + two doors across the central bays, less picture-window area than the photo), bay glass is still very dark/flat, and sign lettering is absent.

Footprint fit: NE end aligns closely (model u=15.7, v=-9.6..7.6 vs footprint corners u≈15.8/-9.8 and 15.5/7.5; front edge v≈-9.5), but the footprint is an irregular heptagon with a diagonal SW tail (to u=-19.3, v=-1.5 and u=-6.4, v=14.5); the model's SW front corner and rear lean-to only approximate that tail, and main-body length 32.2 m is short of the documented 35.7 m. Fit is serviceable, not tight.

Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50
Largest discrepancy: Modelled main body 32.2 x 17.2 m vs documented 117 x 67 ft (35.7 x 20.4 m), with the SW corner/lean-to approximating the footprint's irregular merged tail rather than a documented rectangle; depth shortfall is footprint-supported and reconciled, length shortfall is not fully explained.
Regression: None vs stage 3. Overall bounds unchanged (32.23 x 6.45 m in model x/y, same footprint frame); massing, piers, five-bay/lanai composition, sign band and materials retained, while bay windows gained framing/mullions, heads aligned, gable panels darkened, vents enlarged, and the lean-to was pulled clear of the left-side bay window. Only new blemish is the slightly protruding near-black gable plaque.
Identity: Reassignment accepted as probable. Rejecting nearest 068714e5 (23.8 m length, far short of documented 117 ft/35.7 m) for 20dacb26 (35.2 m min-rect length) remains sound size convergence, reinforced by the NE corner/front-edge alignment above; the irregular SW tail weakens footprint fit, not identity.
Verdict: **PASS**
