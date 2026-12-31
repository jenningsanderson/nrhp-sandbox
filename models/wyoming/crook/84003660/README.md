---
nrhp_ref: '84003660'
name: Sundance State Bank
state: wyoming
county: Crook
city: Sundance
address: 301 Main St.
gers_id: 60c4db55-cfa4-4664-b2de-d17e35105bdb
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; merged skewed footprint (main block + NE wing); split estimated
  from photos, unverified
lon: -104.37977548
lat: 44.40606428
eave_height_m: 8.6
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003660
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; merged skewed footprint (main block + NE wing); split estimated
    from photos, unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.37977548
  lat: 44.40606428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000061ce22ca4d185ac06df0749dfc334640424de3cd50185ac086ae44a0fa334640c6a700184f185ac0a6d997c7f53346407a75e9ba4b185ac0344690eff733464061ce22ca4d185ac06df0749dfc334640
  bbox:
  - -104.3799319
  - 44.4059381
  - -104.3796222
  - 44.4061467
publishable: false
---

# 84003660 - Sundance State Bank

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs digitized and read/viewed (cache-first, NPS pdfhost);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: two stories, quarry-faced Reuter Canyon sandstone (1914), coursed blocks, flat stone sills + radiating flat-arch heads, large evenly spaced windows (glass replaced by textured glass block); recessed southwest entry, single unfluted Doric column on square quarry-faced pedestal; oversized transoms/sidelights, original wood doors; oversized window between the two front doors; molded stone cove belt course above first floor with relief sign panel SUNDANCE STATE BANK; exaggerated parapet with cove belt course, finished arched brackets/panels, stone corner ornaments; semicircular 1914 date stone capping front facade.
- Photos 1+3 viewed: front (SE) facade four upper glass-block windows over sign band, corner entry with column at left (SW), oversized ground window + second door; long SW side elevation evenly spaced windows; one-story stone wing adjoining front to the NE with glass-block windows/door (Photo 3 also shows wing side door/windows, four narrow upper windows on main block above wing roof, rear chimney).

## Match decision

Top candidate `60c4db55` accepted on identity: Overture name 'Sundance State Bank Building', 14.7 m from NRHP point. **Footprint-fit evidence for coordinator (footprintProblem): footprint is a skewed quadrilateral (sides 16.1/18.3/17.9/18.7 m, 314.6 m2), not a rectangle - it merges the two-story main block with the one-story NE wing and is sheared vs the town grid. Modelled inside it as a 10.6 m-wide main block 18 m deep + 6.8 m wing 12.5 m deep, fronts aligned on the footprint front edge; Overture height 4.74 m reflects the wing, not the two-story block.** Anchor unverified.

## Stages

1. Massing: two-story main block + one-story NE wing, flat roofs, raised front parapet, rear chimney.
2. Openings/features: four upper front windows, oversized ground window, two front doors + transoms, recessed SW entry with Doric column/pedestal/steps, sign panel band, date-stone disc, wing windows/doors, evenly spaced SW side windows, narrow upper windows over wing, back windows.
3. Materials/refinement: cove belt-course bands, plinth, wing parapet cap, parapet brackets/panels/corner ornaments; quarry sandstone texture, glass-block accent. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Buff-brown quarry-faced sandstone, pale glass block, dark flat roofs. Main eave/parapet 8.6 m, raised front parapet 9.35 m, date stone 9.55 m; wing 4.4 m (photo proportion).

## Gaps

- Main/wing split inside merged skewed footprint is estimated from photos, not surveyed; wing may be a later addition (not described in Section 7).
- Sign/date lettering not modelled as text; arched brackets approximated as blocks.

## Stage 5

Stage 5 fix (2026-12-30): masses rebuilt as polygons following the skewed merged
footprint quad itself (front/back/side edges on the outline; main/wing junction at
u=1.5 and 12.5 m wing depth remain photo-estimated, not surveyed -- footprintProblem
split still to record in the county index). Exaggerated parapet raised/thickened,
wrapped along the SW side, with finished panels, brackets, corner ornaments and a
larger semicircular 1914 date stone; SW entry recessed with Doric column/pedestal
proud of the facade, oversized transom/sidelights and oversized window between the
doors; pale glass-block grid with stone sills and flat-arch heads; sign panel in
stone with relief letter ticks; coursed sandstone lines; flat roofs behind parapets
on all sides; invented rear windows removed (wing-east openings retained, evidenced
in Photo 3). Total height now 10.35 m (date stone). Render from front+SW-side photo
viewpoint. Status: **PENDING-REJUDGE**.

## Judge reviews

# Judge review — 84003660 Sundance State Bank (Crook County, WY)

Independent judge (not the sculptor), 2026-12-30. Evidence: nomination
Section 7 text and Photos 1 and 3 from the NPS cache
(`84003660-Text.pdf` / `84003660-Photos.pdf`), `render.png`,
`sculpt.py`/`README.md` read for orientation only.
Pass bar (SKILL.md): mean ≥ 3.5, no category < 3, footprint fit ≥ 3.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.90** |

**Verdict: HELD** (mean < 3.5; footprint fit < 3).

## Identity check

Identity confirmed (Overture name "Sundance State Bank Building",
14.7 m from the NRHP point) but **footprint provisional/merged** —
flagged separately from identity: the footprint is a skewed
quadrilateral merging the two-storey main block with the one-storey
NE wing, sheared against the town grid. The model's rectangular
10.6 m main block + 6.8 m wing split inside it, with fronts aligned
on the footprint front edge, is estimated from photos, not surveyed;
the wing is not described in Section 7 at all.

## Largest discrepancy

Footprint fit: the modelled rectangles do not fill or follow the
skewed merged footprint, so on the map the model will sit rotated/
inset against its own GERS outline, and the main/wing junction,
wing depth (12.5 m) and front alignment are guesses. Within the
model, the exaggerated parapet that defines the front in both photos
— cove belt course, arched brackets, finished panels, corner
ornaments, semicircular 1914 date stone — renders as a thin raised
strip with block brackets, blank panels and a tiny date disc, and
does not wrap the side elevation as in Photo 1; the flat roofs read
as sloped planes in the render.

## Regression / detail check

Stage 3 only (no prior judge round). Detail defects: sign panel is a
blank cream band (no SUNDANCE STATE BANK relief, wrong colour against
the stone); glass-block windows are smooth blue-grey slabs with X
triangulation, tall and narrow, with no glass-block grid, flat stone
sills or radiating flat-arch heads; recessed SW entry is a flush door
slab — the recess, oversized transom/sidelights and single unfluted
Doric column on its quarry-faced pedestal barely read; cove belt
courses are flat trim bands; wing east-side door/windows and rear
windows are invented without photo evidence; quarry-faced coursed
sandstone is flat tan.

## Specific fixes (next round, in order)

1. Resolve the footprint: verify main-block/wing split and front
   alignment against the skewed outline (or record footprintProblem
   and model to the outline); do not leave rectangular masses floating
   inside a sheared quad.
2. Parapet: raise and thicken the front parapet, wrap it along the
   SW side, arched brackets + finished panels in stone, larger
   semicircular 1914 date stone centred on the front.
3. Recess the SW entry properly with the Doric column/pedestal proud
   of the facade, oversized transom and sidelights; oversized window
   between the two front doors at photo proportion.
4. Glass-block grid texture/colour (pale, not blue), stone sills and
   flat-arch heads; sign panel in stone with relief lettering or at
   least incised panel proportions.
5. Coursed quarry-faced sandstone material; flat roofs set behind
   parapets on all visible sides so they do not read as slopes.
6. Remove or evidence invented wing-east/rear openings; re-render
   from Photo 1 and Photo 3 viewpoints.

## Re-judge (stage 5)

Independent re-judge (not sculptor/fixer), 2026-12-30, very critical pass per
SKILL.md. Evidence: nomination Section 7 and photos viewed from NPS cache,
stage-5 render.png viewed (render artifacts — triangulation/shading — not
counted as geometry), rounds/stage-5.gltf = candidate.gltf verified.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

Verdict: HELD

Identity flag: Identity confirmed (Overture name 'Sundance State Bank Building'); footprint provisional/merged flag remains — skewed quad merging main block + one-storey wing, main/wing split and wing depth photo-estimated, not surveyed, wing undescribed in Section 7.

Improved/regressed: Improved vs stage 3 (2.90 → 3.20): masses now follow the skewed footprint quad, parapet/date stone/sign/glass-block/entry all improved, invented rear windows removed; no regression found. Still below pass bar.

## Largest remaining discrepancy

The exaggerated parapet that defines the front in both photos is still token: parapet height, cove belt course, arched brackets and finished panels render as a low band with small cream blocks, the semicircular 1914 date stone is a blank disc with ticks, and the SUNDANCE STATE BANK sign is a dotted relief band rather than lettering in stone. Quarry-faced coursed sandstone is uniform tan with regular coursing lines, glass-block windows are tall pale slabs whose grid is faint, and although the masses now follow the skewed merged footprint, the main/wing junction remains an estimate inside that outline.
