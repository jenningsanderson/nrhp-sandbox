---
nrhp_ref: '79000939'
name: Ringgold County Jail
state: iowa
county: Ringgold
city: Mount Ayr
address: 201 E. Monroe St.
gers_id: e965ae87-cade-41b3-acd2-0bfb112e67fa
status: held
held_reason: "independent stage-5 re-judge mean 3.10 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
footprint_problem: too-big
lon: -94.23647514
lat: 40.71175790
eave_height_m: 6.8
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000939
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 2.0}
  footprint_problem: too-big
  held_reason: "independent stage-5 re-judge mean 3.10 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W2-1; see JUDGE.md"
  publishable: false
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.23647514
  lat: 40.71175790
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000b39190ed218f57c0c79860dd1d5b4440a09394aa238f57c01492ccea1d5b4440faade7b5238f57c0c976be9f1a5b44405fbeabd4228f57c0227a08991a5b444065daa3dc228f57c0ff1f274c185b4440d1f2f22a218f57c0b226bb3e185b444001778f22218f57c04c27c8be1a5b444078ec0cf8218f57c0f2237ec51a5b4440b39190ed218f57c0c79860dd1d5b4440
  bbox: [-94.2365546, 40.7116774, -94.2363974, 40.7118505]
publishable: false
---

# 79000939 - Ringgold County Jail

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/text. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held after independent stage-5 re-judge**.
Nomination Text+Photos PDFs fetched cache-first sequentially paced from NPS
pdfhost (no 429) and read/viewed as noted below.

## Evidence (nomination Section 7 / inventory description read; photos viewed unless labelled)

- 1895 two-storey side-gable brick jail on random ashlar foundation, approx 38x27 ft; front/rear nearly identical, east half two very tall segmental-arched cell-block windows, west half shorter windows both floors (office/bath/juvenile cells); two first-floor windows east end, one west end, small louvred attic openings both ends; shallow shoulder parapets lost, narrow raised-brick beltcourse at second-floor window heads, corbelling beneath eaves, brick chimney remains toward south end, small wooden entrance porch replaced in brick/corrugated metal. Photos viewed: north (main) and other elevations.

## Match decision

REASSIGNED: top candidate 0ba48fb3 is named Dollar General (788 m2, 200 E South St) and rejected as wrong building. Candidate e965ae87 (170 m2, 23.6 m from NRHP point, south side of Monroe) accepted: its north lobe (13.3x11.1 m) is the jail, merged in one outline with a south-east lobe left unmodelled; 22af55b9/bb6d97d4 lie north of Monroe and 201 E Monroe main (north) facade faces Monroe from the south. Anchor unverified. **footprint_problem: one-of-several**.

## Stages

1. Massing: footprint-rooted volumes and roof form from nomination/photos.
2. Openings/features: regular rectangular window/door openings in evidenced bays (no fan-triangulated window polys), entrances and identity features.
3. Materials/refinement: wall material with baseColorFactor, trim/bands/cornice/foundation, candidate = stage 5, held pending independent re-judge.

## Palette / heights

Eave 6.8 m, total 8.3 m. Wall [0.48, 0.26, 0.19, 1], roof [0.28, 0.27, 0.26, 1].

## Gaps

- pending-judge; footprint is merged outline (jail north lobe + unexplained south-east lobe unmodelled), identity reassigned from Dollar General top candidate on address/name/size evidence; anchor unverified
- Silhouette checked against nomination/photos: no invented statue/spire; any tower/sign/chimney modelled only where evidenced above.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads (not centroid fan-triangles), sculptor centre set to plan centre so outward offsets point out, openings/bands proud of 1.2 m wall panels, dark accent glazing with trim only as frame border; materials keep explicit baseColorFactor. Regression: bay rhythm/heights otherwise unchanged, no invented statue/spire/signage. Lowered side-gable roof (total 9.0->8.3 m, shallower per photo), segmental-arch head caps on the two very tall east cell-block windows (regular rectangles retained, west shorter pairs both floors, 2 east-end/1 west-end + louvred attic), brick/metal entrance porch emphasised (cornice band, porch door, steps), beltcourse/corbelling retained. Merged SE lobe/rematch still unresolved; footprint_problem one-of-several, anchor unverified. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged (stage-3 judge, see JUDGE.md).

## Re-Judge — stage 5 (independent, 2026-12-31)

HELD, mean 3.10 (massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.0); footprint_problem: too-big; publishable: false. Largest discrepancy: Entrance porch/door not readable in render (photo: small canopy porch at west half) and roof still reads steeper/more hipped than photo's very shallow side-gable; segmental-arch caps on tall cell windows token. Tall east pair vs shorter west pairs, east-end pair, attic opening, beltcourse and chimney now read correctly. Full review in JUDGE.md (Re-Judge section). Index/county README sync is coordinator's.
