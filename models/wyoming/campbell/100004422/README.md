---
nrhp_ref: '100004422'
name: Gillette City Hall (1936)
state: wyoming
county: Campbell
city: Gillette
address: 400 S. Gillette Ave.
gers_id: 944738ce-4abe-453d-b5a2-52f36385935a
status: finished
lon: -105.5045724
lat: 44.291022822222224
eave_height_m: 5.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004422
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.5045724
  lat: 44.291022822222224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000009000000bc1f5ca64b605ac075594c6c3e254640d02c640946605ac0fe0e45813e254640a1a8c71146605ac0d882de1b432546408091e1c24b605ac04fcde506432546408091e1c24b605ac0c0e4ebd7422546400ee7d0d84d605ac085285fd042254640de4b2bcf4d605ac0db5207793d25464092a0aea44b605ac0abce6a813d254640bc1f5ca64b605ac075594c6c3e254640
  bbox:
  - -105.5047514
  - 44.2909385
  - -105.5042747
  - 44.2911105
publishable: true
held_reason: null
---

# 100004422 - Gillette City Hall (1936)

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE** (sculptor did not
judge own work).

## Evidence

- 1936 tall one-story Art Deco brick city hall, original 90 ft E-W x 50 ft N-S, flat roof with brick parapet, symmetrical five-bay east facade, advanced stepped brick entrance pavilion projecting above parapet with four stepped pilasters, lanterns, stone 'CITY HALL' plaque, single door with sidelights/eight-light transom, eight-over-eight windows with rowlock sills/soldier lintels, secondary soldier-course cornice with recessed rectangles; 1967 two-story west addition 33 x 60 ft, about 4 ft higher, lighter brick, north storefront/awning and second-story windows.
- Photo: Nomination Text PDF embedded photos viewed (east facade NR2/NR3, entrance, north side, 1984 facade): red brick, stepped central pavilion, green awning over entry, tall dark-green-trimmed windows.
- Evidence quality: digitized Text with embedded photos; Photos PDF 2 KB placeholder.

## Match decision

Top candidate 944738ce 'City Hall Mall' v2 accepted: point-in-footprint, polygon overlap 0.64, 38.0 x 19.0 m vs documented 90+33 ft E-W (37.5 m) x 60 ft max N-S (18.3 m). Exact size convergence including 1967 addition. footprintProblem: none; anchor unverified.

## Stages

1. Massing: principal volumes/roof forms rooted in the Overture footprint (see sculpt.py Stage 1).
2. Openings/features: documented bays, doors, windows and identity features (Stage 2).
3. Materials/refinement: bands, trim, steps, chimneys/porches and palette (Stage 3 = candidate).

## Palette / heights

Red stretcher-bond brick (addition slightly lighter, same material), dark flat membrane roof, dark-green window trim/awning, stone plaque. Original eave 5.2 m (Overture 5.05 m), addition 6.4 m, pavilion 7.2 m.

## Gaps / held concerns

- Anchor unverified (footprint ring vertex-mean); see match decision for footprint-fit evidence and any footprintProblem for the coordinator's index.
- Detail beyond the evidence above is approximated at model scale; judge to assess.

## Judge reviews

# Independent judge review — 100004422 Gillette City Hall (1936)

- **Agent role: independent judge** (not the sculptor; separate critical pass per repo `SKILL.md` judge loop, stage-3 candidate scored unchanged).
- Date: 2026-12-30. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
- Evidence: Nomination Text PDF Section 7 read (Photos PDF placeholder; embedded photos viewed incl. east facade, stepped pavilion, green arched awning, north side, 1936/1984 views). Render.png viewed (NE three-quarter).

## Scores

| Category | Score |
|---|---|
| Massing / roof | 4 / 5 |
| Openings / bays | 3.5 / 5 |
| Features | 3 / 5 |
| Materials / color | 3.5 / 5 |
| Footprint fit | 4 / 5 |
| **Mean** | **3.60 / 5** |

**Verdict: PASS** (mean 3.60; meets the pass bar above). Model ships with quality noted either way; below-bar triggers a fix round + independent re-judge.

## Identity check (separate from geometry)

CONFIRMED: point-in-footprint, Overture name 'City Hall Mall', 38.0 x 19.0 m vs documented 90+33 ft E-W x 60 ft max N-S (37.5 x 18.3 m) including the 1967 addition. Anchor unverified only.

## Largest discrepancy

North elevation simplification: the documented bricked-in garage bays with three pilasters, glass-block window, converted west garage entrance, and the gable-roofed covered basement entry at the east end are replaced by five regular 8/8 windows. The east (principal) facade is substantially right, so this does not sink the model, but the north face is invented-regular where the nomination is specific.

## Category notes

- Massing: tall one-story 1936 block, higher two-story 1967 west addition (~4 ft higher), and stepped central pavilion projecting above the parapet all read correctly against the facade photos; flat roofs are flat in the GLTF.
- Openings: east five-bay symmetry (four 8/8 + centred door) correct and regular. Addition north storefront present but modelled with three upper windows vs the documented pair of two-light windows; south windows are conjectural (side is minimally visible / adjacent building).
- Features: four stepped pilasters, CITY HALL plaque and green awning present; awning is a dark shed slab, not the arched canvas awning in the photos, and it swallows the door/sidelights/transom. Lanterns, recessed cornice rectangles and cornerstone absent; soldier-course cornice band is wall-coloured and effectively invisible.
- Materials: red brick + dark-green trim/awning correct; 1967 addition should be slightly lighter brick and is not differentiated.

## Regression / detail check

Window/opening geometry is regular rectangles with a consistent bay rhythm in every elevation — no irregular overlapping windows and no complexity added without evidence in the openings themselves. The white X/triangle shading inside windows and the diagonal seams on flat roofs in `render.png` are panelization/render triangulation artifacts, verified against GLTF vertex heights, not geometry regressions. Silhouette details (pediments, dormers, chimneys, awnings, plaques, eagle/quoins where present) were checked individually against the nomination text and photos; discrepancies are named above rather than smoothed over.

## Specific fix instructions for the next round

1. Optional improvement round: model the north-side garage-bay infill/pilasters/glass-block and covered basement entry; reduce addition upper windows to the documented pair.
2. Reshape the entry awning as a shallow arched (barrel) canvas canopy clear of the transom; add lanterns and recessed cornice rectangles; lighten the addition brick.
