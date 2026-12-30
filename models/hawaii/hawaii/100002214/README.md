---
nrhp_ref: '100002214'
name: M.S. Botelho Building and Garage
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3490 Mamane St.
gers_id: c174096f-366a-4207-9306-c0ae7941f4df
status: held
held_reason: shared merged footprint c174096f with First Bank/infill; main depth short
  vs stated 80 ft
lon: -155.465836875
lat: 20.078464
eave_height_m: 7.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002214
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: shared merged footprint c174096f with First Bank/infill; main depth
    short vs stated 80 ft
  sculptor_agent: f05b2e23-9355-4c7e-8168-c3e167dc94cf
  judge_agent: 4cd270a7-17db-42f6-b6d6-092ce4246cdb
  fix_agent: ee00a409-8924-4bba-958d-af3bb63e04db
  rejudge_agent: bfbe1b11-d0b9-45bf-8f02-8fca665125d6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.465836875
  lat: 20.078464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d0cbcddce86e63c0614381881e1434400932a770e96e63c001463c7e1414344093358f68e76e63c0409072e60d1434403f7febd4e66e63c0a08db7f017143440d0cbcddce86e63c0614381881e143440
  bbox:
  - -155.4659961
  - 20.0783371
  - -155.4656777
  - 20.0785909
publishable: false
---

# 100002214 - M.S. Botelho Building and Garage

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Section 7 read; nomination photos in Text PDF viewed (Photos PDF placeholder). Two-story shiplap main approx. 50x80 ft, three bays, five upper 4x4 double-hung sash, stepped false front with chevron apex and centered lunette vent, front-facing totan gable behind, green pent awning on six paneled Doric columns wrapping Hilo side; single-story garage approx. 40x70 ft to Waipio, gabled totan roof, shiplap parapet, diagonal-board sliding doors, rear gable extension. Cream walls, tan trim, green metal roofs (photos).

## Match decision

MERGED/SHARED FOOTPRINT, flagged: main modeled as west/center u=-14.1..1.2 of merged c174096f (east strip is First Bank 100001916, same GERS, coordinator to group); garage is separate footprint d92c059d immediately west (u=-25..-14.1, 10.9x24.3 m vs stated 40x70 ft), included as second FOOTPRINTS entry. Plot plan + front-width arithmetic (garage 12.2 + main 15.2 + infill + First Bank ~10 = 28.2 m c174 front) support this. Identity confidence: high; footprint fit limited by merge and stated 80 ft main depth vs 18.5 m footprint depth.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented (or labeled inferred) doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/columns/steps, palette.

## Palette / heights

Eave 7.0 m, total 9.0 m (see sculpt.py docstring for basis;
Overture height/floors were null for the chosen footprint unless noted).

## Gaps

Infill/First Bank east strip not modeled. Hilo-side awning wrap extends into infill gap approx. Rear stairs/landing complex simplified/omitted.

## Stage 5 (judge fix round, re-judge pending)

Largest discrepancy fixed: the false front is rebuilt as a shallow stepped
chevron — stepped shoulder at 7.85-8.15 m, sloped chevron sides rising to
a central apex at 8.85 m (total height lowered from 9.0 m), lunette vent
centered in the chevron field with wood-slat ventilators, painted
name/date sign band below, and the generic bracket row at 7.85 m removed.
Three storefront bays completed per Section 7: center recessed double
doors flanked by canted two-pane windows and 8-lite display windows;
Hilo bay display window + single door; Waipio bay door with nine-pane
window flanked by paired display windows; wood-slat transoms over all
storefront openings; stair door immediately right of the garage kept
distinct. Hilo side: five pairs of 2x2 sash (was four singles) in a
composition-shingle upper wall (trim overlay), covered walkway deck,
posts and railing under the awning wrap. Rear: pediment coping,
semicircular vent retained, three lower windows, stair/landing complex to
an upper rear door, raised understory slat skirt. Garage sliding doors
recoloured cream (trim) with diagonal boarding strips and centre seam;
awning columns now stand on concrete-block bases; garage parapet retained.
Quality verdict unchanged (HELD, judge mean 3.30); re-judge pending.

## Judge reviews

# Judge review — 100002214 M.S. Botelho Building and Garage

Judge identity: independent judge (did not sculpt). This agent did not sculpt
this building; review is against nomination evidence and the candidate model
only. No sculpt.py/README/index files were edited by the judge.

Evidence basis: Section 7 + summary read in cached Text PDF; Photos PDF is a 1,965-byte placeholder PNG, so embedded nomination Photos #2, #3, #9, #10, #14 in the Text PDF were viewed (Mamane facade, garage bay, Hilo side/walkway, makai rear). Render.png plus opposite/azimuth re-renders viewed.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / colour | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.30** |

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Category notes: Massing: two-story main + single-story garage + rear garage extension, awning wrap; main depth 18.5 m vs stated ~80 ft (24.4 m) and false-front height overdone. Openings: upper five sash right, storefront/side/rear counts incomplete. Features: six Doric columns, lunette, parapet present; sign, railings, stairs missing. Materials: cream/tan/green broadly photographic; Hilo shingle wall and garage-door colour missed. Footprint: merged/shared c174096f main strip + separate garage d92c059d; identity high, fit capped by merge/depth.

## Regression / detail pass

Upper front sash: five equally spaced, regular — correct. Ground storefronts are over-regularized into generic windows, losing canted/transom rhythm. Silhouette detail error is the chevron-vs-block apex (cf. statue-vs-spire class). No window-shape over-complication; if anything under-differentiation.

## Largest discrepancy

The stepped false front is modeled as three blunt rectangular tiers (to 9.0 m) with a small lunette, whereas Section 7/Photo #2 show a shallow stepped chevron pediment — sloped chevron apex, centered lunette with wood-slat ventilators, painted name/date — sitting much closer to the eave; the model's apex reads as a wedding-cake block, not the documented silhouette.

## Specific fix instructions (next round)

1. Rebuild the false front as a shallow stepped chevron: sloped sides rising to a central apex, lunette centered in the chevron field, name/date sign band; lower total height toward the photographed proportion and remove the generic bracket row at 7.85 m unless evidenced.
2. Complete the three storefront bays per Section 7: center recessed double doors flanked by canted two-pane windows with wood-slat transoms and 8-lite display windows; Hilo bay display window + single door; Waipio bay door with nine-pane window flanked by paired display windows with transoms; keep the stair door immediately right of the garage distinct from the Waipio storefront.
3. Hilo side: five pairs of 2x2 sash (not four singles) in composition-shingle upper wall, covered walkway with railing; rear: pediment coping/semicircular vent, documented window counts, stair/landing complex and raised understory. Garage sliding doors should be cream diagonal-board, not brown accent, with parapet and awning columns on concrete-block bases.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: cached nomination Text PDF Section 7 (Photos PDF is a
1,965-byte placeholder; embedded photos as noted above) or, where marked,
not-digitized status. Viewed `render.png`, an opposite-elevation re-render
from `candidate.gltf` (hash-identical to `rounds/stage-5.gltf`), and
stage-3 front/opposite for regression. No sculpt.py/README/index edited.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 4.0 |
| Materials / colour | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.50** |

Verdict: **PASS** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Stage-5 fix verified: false front is now a shallow stepped chevron (apex 8.85 m, down from 9.0 m blunt tiers) with centered lunette/wood-slat ventilators and name/date sign band, generic bracket row removed; three storefront bays completed (center recessed double doors, canted windows, 8-lite/9-pane displays, wood-slat transoms, distinct stair door); Hilo side five pairs of 2x2 sash in shingle-overlay wall with walkway deck/posts/railing; rear coping/vent, stair/landing, slat skirt; cream diagonal-board garage doors, column bases. Regression vs stage-3: upper five sash and storefront rhythm regular, chevron-vs-block silhouette error corrected, no window over-complication.

Largest remaining discrepancy: Footprint/depth: main depth ~18.5 m vs stated ~80 ft (24.4 m) on merged/shared c174096f (east strip is First Bank) caps footprint at 3.0; sign is a band without lettering and the chevron/lunette read small at map scale. Borderline pass.
