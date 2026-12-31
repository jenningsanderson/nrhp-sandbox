---
nrhp_ref: 262542
name: Gomes, Frank and Theresa, House
state: hawaii
county: Maui
city: Makawao
address: 32 Pakani Place
gers_id: acc71d9f-4540-48ff-a7e9-5697606fd5e8
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -156.31464533333335
lat: 20.846458666666667
eave_height_m: 3.45
total_height_m: 5.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000616.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000616.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000616
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1b6508ac-f0b3-4e9c-bf7a-0af04f91191c
  judge_agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d
  fix_agent: afa0264f-cea8-4f9e-9dec-f6ef815800a5
  rejudge_agent: 59c320d9-0290-41da-8594-38fc6daad973
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.31464533333335
  lat: 20.846458666666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006ea6423c128a63c058fe7c5bb0d834407a54fcdf118a63c079e75086aad834404b04aa7f108a63c04d840d4fafd834402d5e2c0c118a63c00d1afa27b8d83440d38558fd118a63c0a9bc1de1b4d83440e57d1ccd118a63c0c93d5dddb1d834406ea6423c128a63c058fe7c5bb0d83440
  bbox:
  - -156.314726
  - 20.846352
  - -156.314514
  - 20.84656
publishable: false
---

# 01000616 - Gomes, Frank and Theresa, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Section 7 read (3 pp + floor plan); Photos viewed (front). Quotes: "2,094 square-foot house...post and pier construction and modified hip roof with overhanging eaves"; "single-story house is a complex H floor plan"; "Lanais span the areas between the east and west wings in both the front and rear"; "Bay windows are located on the front (north) end of the east and west wings. Four double-hung windows are in each bay"; "roof is comprised of gables over a moderately-pitched hip...Attic vents constructed of vertical slats are beneath each gable"; "exterior walls...plain cedar shingles"; "Lattice has been added below the floors".

## Match decision

Chosen nearest acc71d9f (6.5 m, 283.7 m2, L-shaped hexagon, Overture height 3.68 m): footprint area fits 2,094 sq ft (194.5 m2) house + lanais/bays, height fits single story + hip eave. bdca1ded (10.4 m, 973.2 m2, 29-vertex merged blob) rejected as merged neighbours/vegetation; 7f023f6a/6741b637 are neighbouring houses SW. FLAGGED: L-shaped footprint vs documented H plan - notch treated as front-lanai court; H wings/lanais approximated inside it.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, vents/columns/steps, palette.

## Palette / heights

Eave 3.45 m, total 5.7 m (evidence in sculpt.py/README above;
Overture height where available noted in match decision).

## Gaps

H-plan geometry approximated within L footprint; triangular corner soffits, jigsaw balustrade detail, and 22 ft wall extensions simplified. Cookhouse/cistern/Portuguese oven (contributing, NumCBldg=2) not modelled - matched building only.

## Stage 5 fix round (judge HELD 2.80)

Addressed largest discrepancy (collapsed H plan + oversized gables): west
wing front aligned with east at v=7.35 so both bay windows and wings form
the symmetric H front with lanai between (L-footprint notch = lanai court;
match/GERS unchanged, plan-fit flag stands); gables shrunk to small low
3.4 m-wide gables (eave 3.9/ridge 4.75 m, front and rear, outer ends only)
on a lower hip (total 5.7 -> 5.15 m); bay windows rebuilt as angled cant
bays with white mullions/sash rail; attic vents shrunk; wall panelization.
Saved rounds/stage-5.gltf, re-rendered render.png. Front-matter
verdict/heights left for coordinator/re-judge.

## Judge reviews

# Independent judge review — 01000616 Gomes, Frank and Theresa, House

Judge agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d (independent judge, did not sculpt; Maui tranche A)
Evidence judged: README.md, sculpt.py, render.png, nomination Section 7 and photos from cache where digitized (see per-building notes). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 2.5/3.0/3.0/3.0/2.5 = 2.80
Verdict: HELD
Largest discrepancy: H-plan collapsed into the L-shaped footprint: west wing/bay end at v=1.75 while east wing reaches v=7.35, so the two front bay windows and wings are ~5.6 m out of alignment instead of forming the symmetric H front with lanai between, and three oversized gable pyramids sit on the hip where the photo shows small low gables.

## Per-category justification

- Massing/roof 2.5/5: Single-storey post-and-pier house with modified hip and front/rear lanais is the right concept, but wing asymmetry destroys the H massing, and the three roof_gable blocks (to 5.15 m on a 5.7 m hip) are far larger/taller than the small gables over centre and wing ends in the front photo. Render roof reads as three pyramids, not gables over a moderately pitched hip.
- Openings/bays 3.0/5: Bay windows at both wing fronts, double lanai doors flanked by windows, and regular double-hung side windows are present. Bays are flat glass bands, not angled cant bays with four double-hung windows and white trim as photographed; west bay is recessed/hidden in render; documented six-over-six and triple sliding kitchen window not distinguished.
- Features 3.0/5: Lanai posts/rails both sides, attic vents under gables, lattice skirt, front/rear steps present. Jigsaw balustrade, triangular corner soffits, stepped stone porch railings and 22 ft wall extensions simplified/absent; vents float on the oversized gables.
- Materials/color 3.0/5: Brown cedar-shingle tone plausible, dark asphalt roof right; texture is clapboard not coursed cedar shingles, and the conspicuous white window/trim paint in the photo is missing.
- Footprint fit 2.5/5: Nearest footprint and area/height fit the 2,094 sq ft house, but L-shaped hexagon contradicts the documented complex H plan; model extents (19.2 x 16.5 m) and asymmetric wings are an approximation forced into it, with lanai decks/bays protruding. Identity plausible by proximity/size, plan fit poor.

## Regression / detail pass
- Window regularity: checked against text/photo bay rhythms above; invented-regular rear/side fenestration and triangular/bow-tie window and wall-facet artifacts in render.png are defects, not detail.
- Silhouette details: roof form, porch/portico, gables, louvers/vents and steps checked against Section 7/photos above; no statues/finials/signage documented for this building.
- Identity/match: see footprint-fit justification above, including reassignment and Lahaina-fire flags where applicable.
- No sculpt.py/README/index edited by judge; stage-3 candidate judged unchanged.


## Re-judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-judged: JUDGE.md initial scores, README.md incl. stage-5 note, sculpt.py, new render.png; nomination text/photos as cited in initial review (digitized/text-only/not-digitized status unchanged). Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Re-judge scores: 3.0/3.0/3.0/3.0/2.5 = 2.90
Verdict: HELD
Largest discrepancy: H-plan alignment is achieved only against an L-shaped footprint (plan-fit flag stands), and cant bays/white trim are not legible in render under the dominant dark roof.

Massing/roof 3.0: west/east wings aligned at v=7.35 forming symmetric H front, gables shrunk to 3.4 m wide/4.75 m ridge on 5.15 m hip; render still shows multiple pyramid-like gable bumps and roof dominance. Openings 3.0: cant bays with white mullions/sash rail coded, but bays barely read in render and side windows show bow-tie clipping. Features 3.0: lanais, rails, vents, lattice, steps present; jigsaw balustrade/soffits still simplified. Materials 3.0: brown shingle tone/dark asphalt plausible, texture still clapboard not cedar shingle, white trim weak in render. Footprint 2.5: nearest/area fit but L hexagon contradicts documented H plan.

Regression check vs stage 3: No regression vs stage 3 in documented features; wing alignment and smaller gables improve massing, footprint/plan conflict unchanged and now explicit.
