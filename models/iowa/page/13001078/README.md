---
nrhp_ref: '13001078'
name: Clarinda Carnegie Library
state: iowa
county: Page
city: Clarinda
address: 300 N. 16th St.
gers_id: f811b27d-f0a5-4200-8b39-8fd4267ce9d8
status: held
held_reason: "Independent re-judge below bar (mean 3.20): Full-height Doric portico/pediment, red clay-tile hip and window bands now read well, but the near-square named outline still contradicts the documented 62x50 ft plan and Photos PDF remains not digitized."
footprint_problem: wrong-shape
lon: -95.03833975
lat: 40.74058383
eave_height_m: 7.8
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001078
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: "Independent re-judge below bar (mean 3.20): Full-height Doric portico/pediment, red clay-tile hip and window bands now read well, but the near-square named outline still contradicts the documented 62x50 ft plan and Photos PDF remains not digitized."
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.03833975
  lat: 40.74058383
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000bac6c26b72c257c0bd59deb0c85e44408a42267472c257c085d21742ce5e4440ca6a5fe575c257c0cc988235ce5e4440f9eefbdc75c257c099df1fa5c85e4440bac6c26b72c257c0bd59deb0c85e4440
  bbox: [-95.0384598, 40.7404976, -95.0382309, 40.7406731]
publishable: false
---

# 13001078 - Clarinda Carnegie Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/description. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here. Status: **held, HELD (independent re-judge stage 5, mean 3.20)** (stage-5 fix applied). Nomination Text+Photos PDFs fetched cache-first from NPS
pdfhost (paced, sequential) into the shared Iowa nps-cache and read/viewed,
except where noted not digitized.

## Evidence

1908-09, William W. Welch, Classical Revival Carnegie library, approx. 62x50 ft, one storey + raised basement, buff pressed brick, dark vitrified-brick basement, stone watertable, red clay-tile hipped roof; east facade three bays, full-height portico with Doric columns and classical pediment, stained-glass sidelights and leaded transom, bands of three windows each floor; south two bays with basement egress door, west nine first-floor / eight basement windows with flush pediment, north two bays with chimney. Photos PDF not digitized (NPS placeholder); nomination Text PDF photo log/figures and detailed Section 7 used.

## Match decision

**Reassigned**: index match `ba6b5d58` (50.2 m2 fragment at NRHP point) rejected. Chosen `f811b27d` named Clarinda Carnegie Art Museum (332.7 m2, OSM+ML, centroid ~211 m south of NRHP point): NW corner of N. 16th/Chestnut, Westminster Presbyterian named footprint ~49 m north and First Christian ~69 m east across 16th St., exactly as nomination site description; NRHP locator point is displaced north. Outline 17.8x18.8 m vs documented 18.9x15.2 m. **footprintProblem: wrong-shape**; sculptor footprint-fit estimate 2.5/5. Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py` docstring).
2. Openings/features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette wall [0.72, 0.58, 0.42, 1],
   roof [0.55, 0.25, 0.18, 1], accent [0.24, 0.38, 0.34, 1], texture brick. Eave
   7.8 m, total 10.7 m. Candidate was stage 3, HELD (independent judge mean 2.75/5).
4. Judge gate (stage 4, JUDGE.md): HELD below pass bar.
5. Stage-5 fix addressing the judge's largest discrepancy: east portico enlarged to full-height classical proportions: entablature/pediment widened and raised, Doric columns thickened (r=0.56 m) and spaced to +/-3.9 m with bases and capitals, podium/knee walls widened, steps widened, dentils under pediment cornice; window bands verified against narrative (east bands of three each floor, west nine first-floor/eight basement) and given stone sill bands. Wrong-shape footprint (near-square outline vs documented 62x50 ft) unchanged -- model stays on the named outline.
   Candidate = stage 5, HELD (independent re-judge stage 5, mean 3.20); no new scores
   claimed. Sculpt.py cleaned to a no-argument final-model script (no stage
   parameter); verified `rm candidate.gltf && uv run python sculpt.py`
   rewrites a candidate identical to `rounds/stage-5.gltf`, re-rendered
   to `render.png`.

## Gaps

- Exterior photos not digitized in Photos PDF; portico/pediment proportions from narrative; outline depth exceeds documented plan, modelled on outline.
