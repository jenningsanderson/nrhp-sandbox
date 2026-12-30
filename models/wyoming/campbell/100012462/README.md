---
nrhp_ref: '100012462'
name: Clinker Stone House
state: wyoming
county: Campbell
city: Weston
address: 509 Elk Creek Road
gers_id: 383c2efc-ddbe-4857-9fad-c7d9aebd709e
status: finished
lon: -105.4935239
lat: 44.79956215714286
eave_height_m: 3.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012462
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.4935239
  lat: 44.79956215714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000002aea27f7965f5ac0fc98c57a596646405a29a9b8965f5ac0ecdd1fef55664640a8284d39955f5ac08c03f923566646406c9ad255955f5ac015b3b9c557664640efa99cf6945f5ac062ac25d35766464031992a18955f5ac0eab70abd596646402aea27f7965f5ac0fc98c57a59664640
  bbox:
  - -105.4935892
  - 44.7994975
  - -105.493467
  - 44.7996136
publishable: true
held_reason: null
---

# 100012462 - Clinker Stone House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE** (sculptor did not
judge own work).

## Evidence

- NPS Text/Photos 2 KB placeholders; substitute nomination PDF from City of Gillette GHPC (509-elk-creek-road.pdf) read: c.1940 rectangular multi-story Minimal Traditional ranch house facing west to Elk Creek Road, side-gable roof on north-south axis, rubble clinker stone in concrete mortar, raised-seam metal roof, clinker stone chimney through north gable peak, metal lap siding in gable ends/second story, full-width shed-roofed west porch (recent), centered west entrance with 8/8 windows either side plus smaller third, south facade two 8/8 lower + paired 1/1 upper, east shed dormer (1960s) + enclosed clinker-stone porch, poured concrete foundation/basement in hillside.
- Photo: Substitute nomination Figures 1-10 viewed: dark reddish-brown rubble stone walls, white gable ends, dark gray metal roof, prominent stone chimney at north gable, new wood-post west shed porch, white-framed windows.
- Evidence quality: NOT digitized at NPS (2 KB placeholders); substitute full nomination PDF via City of Gillette GHPC with photos.

## Match decision

Candidate 383c2efc v4 accepted: 13.6 m from NRHP point, centroid matches published 44.7996,-105.4935, 9.7 x 12.8 m includes west porch + east enclosed porch, height 3.73 m (eave). Larger candidates bacb4d44 (177 m2, north) and 7b3ae8bb (281 m2) are ranch outbuildings/modern farmhouse per setting description. footprintProblem: ML outline slightly irregular, anchor unverified.

## Stages

1. Massing: principal volumes/roof forms rooted in the Overture footprint (see sculpt.py Stage 1).
2. Openings/features: documented bays, doors, windows and identity features (Stage 2).
3. Materials/refinement: bands, trim, steps, chimneys/porches and palette (Stage 3 = candidate).

## Palette / heights

Dark reddish-brown rubble clinker stone, white metal lap siding gable ends, dark gray raised-seam metal roof, white window frames. Eave 3.1 m, ridge 5.6 m, chimney 6.4 m.

## Gaps / held concerns

- Anchor unverified (footprint ring vertex-mean); see match decision for footprint-fit evidence and any footprintProblem for the coordinator's index.
- Detail beyond the evidence above is approximated at model scale; judge to assess.

5. Stage-5 fix round (2026-12-30, addressing independent judge HELD 3.30): east upper story rebuilt as long 1960s shed dormer with white metal lap-siding face at the eave and three full evenly-spaced 1/1 windows (was small dormer, slit windows, stone to eave); enclosed-porch upper wood/lap siding differentiated from stone partial walls, porch door + north window added, east lower windows repositioned to documented southern 6/6 + 1/1. Roof pitch lowered (ridge 5.6 -> 5.0 m), chimney slimmed (0.95 -> 0.65 m, 5.9 m), west 8/8s respaced symmetrically about centred door with smaller third near north end, porch posts wood-coloured. Regression check: openings regular; render X/diagonal shading is triangulation artifact. Status: **pending-rejudge**.

## Judge reviews

# Independent judge review — 100012462 Clinker Stone House

- **Agent role: independent judge** (not the sculptor; separate critical pass per repo `SKILL.md` judge loop, stage-3 candidate scored unchanged).
- Date: 2026-12-30. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
- Evidence: NPS Text/Photos are 2 KB placeholders; substitute full nomination (City of Gillette GHPC) Section 7 read and Figures 1-10 viewed (current west/north/south/east views, stone detail, pre-renovation views). Render.png viewed (SE three-quarter).

## Scores

| Category | Score |
|---|---|
| Massing / roof | 3 / 5 |
| Openings / bays | 3 / 5 |
| Features | 3.5 / 5 |
| Materials / color | 3.5 / 5 |
| Footprint fit | 3.5 / 5 |
| **Mean** | **3.30 / 5** |

**Verdict: HELD** (mean 3.30; does not meet the pass bar above). Model ships with quality noted either way; below-bar triggers a fix round + independent re-judge.

## Identity check (separate from geometry)

CONFIRMED: footprint 13.6 m from NRHP point, centroid matches published 44.7996, -105.4935, plan includes west porch + east enclosed porch; larger nearby candidates are ranch outbuildings per the setting description. ML outline slightly irregular; anchor unverified.

## Largest discrepancy

East elevation / second story: the nomination and Fig. 3-4 show metal lap siding on the second story and gable ends with a long 1960s shed dormer and three evenly spaced upper 1/1 windows; the model keeps stone walls to the eave all round and shrinks the upper east story to a small dormer with three slit windows. The white-sided upper east face is a major visible surface and it is largely absent.

## Category notes

- Massing: side-gable N-S house, full-width west shed porch, east enclosed porch and north-gable chimney are the right parts; roof pitch (3.1 m eave to 5.6 m ridge over ~3 m half-span) is steeper than the photos, and the chimney is oversized with a heavy cap vs the slender rubble stack in Fig. 1/7.
- Openings: west door + three windows present but spacing (t=0.20/0.72/0.90) breaks the documented symmetry of two 8/8 flanking the centred door plus a smaller third at the north end. South two lower 8/8 + paired upper 1/1 correctly placed in the gable. East lower windows undercounted.
- Features: west porch posts (white/trim in model, natural wood in photos), east enclosed porch and dormer present; enclosed-porch upper wood/lap siding not differentiated from stone.
- Materials: dark reddish-brown stone, white gable ends, dark gray metal roof is the right palette; flat stone colour cannot show rubble texture but hue is close.

## Regression / detail check

Window/opening geometry is regular rectangles with a consistent bay rhythm in every elevation — no irregular overlapping windows and no complexity added without evidence in the openings themselves. The white X/triangle shading inside windows and the diagonal seams on flat roofs in `render.png` are panelization/render triangulation artifacts, verified against GLTF vertex heights, not geometry regressions. Silhouette details (pediments, dormers, chimneys, awnings, plaques, eagle/quoins where present) were checked individually against the nomination text and photos; discrepancies are named above rather than smoothed over.

## Specific fix instructions for the next round

1. Model the east upper story as white metal lap siding with the long shed dormer and three full 1/1 upper windows; differentiate enclosed-porch siding from stone.
2. Lower roof pitch toward the photos, slim the chimney and cap, respacing west windows symmetrically about the door with the smaller third window at the north end; make porch posts wood-coloured.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), 2026-12-30. Evidence re-checked: nomination Section 7 (or substitute/no-digitized status where applicable), cached photos, render.png, and sculpt.py geometry where render triangulation/painter artifacts were in question. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| Mean | 3.50 |

Verdict: PASS

## Largest remaining discrepancy

The east shed dormer is now present as a white metal-lap face with three full 1/1s and the enclosed-porch upper siding is differentiated from stone, as Section 7 / Figures 3-4 require, but the dormer windows are oversized and set low (0.85 x 1.0 m at 3.35-4.35 m) versus the smaller, higher upper windows in Figure 3, and the dormer box/roof intersection with the main slope reads clumsily in the render (verified in sculpt.py: dormer walls 0.4-2.95 u, shed roof 4.95->4.55 m — this is geometry, not just painter artifact). The slimmed chimney still carries an oversized cap, the north paired 1/1 is a single window, and flat stone colour cannot show rubble texture. Borderline pass.

Identity flag: CONFIRMED — footprint 13.6 m from NRHP point, centroid matches published coordinates, plan includes west porch + east enclosed porch; larger nearby candidates are ranch outbuildings. ML outline slightly irregular; anchor unverified.

Fix round vs round 1: IMPROVED (3.30 -> 3.50); east upper story, roof pitch, chimney, west-window symmetry and wood porch posts all addressed, no opening-regularity regression.
