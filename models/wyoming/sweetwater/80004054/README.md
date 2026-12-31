---
nrhp_ref: '80004054'
name: First National Bank Building
state: wyoming
county: Sweetwater
city: Rock Springs
address: 502 S. Main St.
gers_id: 7d62c03a-a0c0-4c60-a3be-21ebed430c45
status: finished
held_reason: null
lon: -109.219641725
lat: 41.586514275
eave_height_m: 11.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004054
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
footprint_problem: none — exact-name, point-in-footprint, 41x142 ft vs nomination
  40x140 ft
anchor:
  lon: -109.219641725
  lat: 41.586514275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000007dcb9c2e0b4e5bc0fee263c10ecb4440c8e07206104e5bc0ff33942419cb4440c15f8209124e5bc0e83fb50b17cb444041aa17320d4e5bc0532faea70ccb44407dcb9c2e0b4e5bc0fee263c10ecb4440
  bbox:
  - -109.2198509
  - 41.5863237
  - -109.2194325
  - 41.5867048
publishable: true
---

# 80004054 - First National Bank Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself;
clean final script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement); candidate hash
equals stage 3 (verified). Rendered with `pipeline/manual/render_fit.py` from the nomination
photo viewpoint (`render.png`) and visually compared. No generic generator, no photo textures.
Index/county README/JUDGE are the coordinator's; not touched here. Status: **pending-judge**.

## Evidence

Evidence: Section 7 read; Photos 1 (NW facade), 2 (NW+NE), 3 (NW+SW) viewed. 40x140 ft
rectangular 3-storey + basement row/end building, 3 bays across main (NW) facade, glazed
architectural terra cotta on N/S/W facades, brick stretcher-bond east facade, plinth, belt
course at first-floor height, terra-cotta panels at third storey, sloping roof obscured by
parapet with entablature on three sides, decorated pediment/sign on north facade, single
exterior stack chimney, flat openings with decorated heads, two-sash mullioned main windows
with six-pane transom, upper windows fixed centre pane flanked by double-hung sidelights
with three-sash transom and lugsills, central north double-leaf door with double-curved
pediment head and engaged columns, SW-corner first-floor drive-in alteration (1969).
Match: exact-name top candidate, point-in-footprint, footprint 12.6x43.2 m = 41x142 ft
against nomination 40x140 ft. u=NE along facade, v=NW; facade at +v.

NPS Text + Photos PDFs fetched cache-first (were missing) sequentially into the shared Wyoming
NPS cache; Section 7 read and photos viewed as contact sheets. No Mapillary/substitute photos used.

## Match decision / footprintProblem

none — exact-name, point-in-footprint, 41x142 ft vs nomination 40x140 ft

Chosen GERS `7d62c03a-a0c0-4c60-a3be-21ebed430c45` version 1 (Overture 2026-12-16.0), anchor =
footprint-ring vertex-mean (-109.219641725, 41.586514275), never the NRHP point. Anchor unverified.

## Stages

1. Massing/roof rooted in the Overture footprint.
2. Openings/features from nomination text + photos.
3. Materials/refinement: bands/cornices/ornament/chimneys as specified in `sculpt.py`.
   Candidate = stage 3.

## Palette / heights

Cream glazed terra cotta (ashlar texture), dark glazing, grey sloping roof; brick east facade as dark overlay (material palette limit).
Three storeys: ground 4.2 m, upper floors 3.4 m each, parapet/cornice to 12.6 m, from nomination (40x140 ft, 3 storeys) and Photos 1-3 proportion.

## Gaps

- SW drive-in alteration simplified to one wide opening; interior banking/store rooms unmodelled; sign lettering not modelled (panel + finial only).
- Heights are proportion-derived where the nomination gives no dimension; judge to verify.

## Judge reviews

# 80004054 First National Bank Building — Stage 3 Judge

Independent judge (not the sculptor), stage-4 gate scoring stage 3 unchanged.
`candidate.gltf` verified byte-identical to `rounds/stage-3.gltf`
(sha256 c5864155803d3e6f836b6a3aa087d13dbf3fb59103dc48b9e0110dff971bd2f2).
Ship-everything/honest-quality rules apply: a PASS here is decent, not excellent.

## Evidence summary
Section 7 and Photos 1–3 (NW facade, NW+NE, NW+SW) from the cached nomination.
40x140 ft rectangular three-storey-plus-basement row/end building, three bays on
the main facade, glazed architectural terra cotta on three facades, stretcher-bond
brick east facade, plinth, first-floor belt course, third-storey terra-cotta
panels, sloping roof behind a parapet/entablature on three sides, decorated
north pediment/sign, one exterior stack chimney, flat decorated window heads,
two-sash mullioned main windows with six-pane transoms, upper fixed centre pane
flanked by double-hung sidelights with three-sash transom and lugsills, central
double-leaf door with double-curved pediment head and engaged columns, and the
1969 SW-corner drive-in alteration. Render and `sculpt.py` checked: WALL is cream
[0.92,0.88,0.78] with ashlar texture; the near-black long side in the render is
partly shading/texture, but the east brick overlay is coded `accent`
[0.16,0.18,0.22], so that facade really is modelled far too dark for brick.

Identity flag: correct — exact name, point-in-footprint, and 41x142 ft modelled
footprint against the nomination's 40x140 ft converge.

footprintProblem: none

## Scores
| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 5.0 |
| Mean | 3.8 |

Verdict: PASS

Pass-bar assessment: mean 3.8 >= 3.5, no category < 3, footprint 5.0 >= 3 — bar met.

## Largest discrepancy
The north pediment/sign and entablature are much weaker than in Photos 1–2: the
photographed raised sign panel, projecting cornice and finial dominate the
silhouette, while the model has a low flat trim panel, a thin cornice band and a
tiny cylinder finial that barely read in the render.

## Other discrepancies
- East brick facade is a near-black accent overlay, not red/brown stretcher-bond
  brick; the chimney is likewise a black accent box, taller and blunter than the
  slender capped stack in the photos.
- Upper windows read as generic gridded panes rather than fixed centre pane plus
  double-hung sidelights with a three-sash transom; decorated heads, lugsills and
  third-storey panels/cartouches are present but very flat.
- Long-side bay counts (seven SW, six NE) are plausible but not firmly evidenced
  bay-by-bay in the photos; the SW drive-in alteration is one wide opening only.
- Sign lettering is absent (panel only), acceptable at this scale but noted.

## Fixes
None required for the pass bar. Optional later polish: deepen the entablature,
raise the sign panel/finial, recolour east brick and chimney to brick tones, and
sharpen upper-window tripartition.
