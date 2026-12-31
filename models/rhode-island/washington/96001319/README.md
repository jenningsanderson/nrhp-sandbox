---
nrhp_ref: '96001319'
name: Cottrell House
state: rhode-island
county: Washington
city: South Kingstown
address: 500 Waites Corner Rd.
gers_id: f3d464e8-3fea-4dce-8c35-e03f3e9bc900
overture_version: 2
status: held
lon: -71.5646158
lat: 41.4922191
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001319
sculpt: sculpt.py
anchor:
  lon: -71.5646158
  lat: 41.4922191
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d23aaa9a20e451c02eeef5a402bf44407dee5fb422e451c0e6c52ef603bf44401294916923e451c0a6c86b6f01bf4440b2e77cc223e451c0052dc9a601bf44405380835124e451c0f46beba7ffbe4440b9c1f5cd22e451c05a65a6b4febe4440d77e7c5322e451c0ac8bdb6800bf4440ef95d46421e451c09b96b3d2ffbe4440d23aaa9a20e451c02eeef5a402bf4440
  bbox:
  - -71.5647167
  - 41.492148
  - -71.56449
  - 41.4923084
publishable: false
held_reason: reassigned outside top candidates to published-coordinate house footprint;
  identity provisional
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: reassigned outside top candidates to published-coordinate house footprint;
    identity provisional
  sculptor_agent: bbba6410-f327-4d28-9498-0ad0f06d0ea7
  judge_agent: d04d2671-5bd4-4207-b18d-ebf1b272e6e4
  fix_agent: c2c7de60-b717-4aa3-ad0f-1354435412fc
  rejudge_agent: d0eae18d-b450-4280-bdd5-ecb1643dbe77
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001319 — Cottrell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && ~/.local/bin/uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Cottrell House c.1790 Federal: 5-by-3 bay 2.5-story flank-gable brick center-chimney farmhouse facing NE, 2-by-2 bay 2-story end-gable rear (SW) ell, stone foundation, vinyl over clapboard, wood cornice/eaves/returns, asphalt roof, center 8-panel door Doric pilasters segmental fanlight pediment modillions granite step, 6/6 sash main, 2/1 ell, enclosed hipped porch NW ell, rectangular bay window at main/ell junction. Photo1 view SW of facade: white main+ell, center chimney, bay window. Barn SW, 4-bay garage NW (not modelled).

## Match decision

REASSIGNED outside top candidates: top-2 4496f400/f243e33d are 492/556m2 SW barn-complex rectangles (polygon-overlap only, 128/150m from parcel point) rejected as barns. Chosen f3d464e8 v2 area173m2 h5.9 at published coords 41.49222,-71.56472 (house), NE of barn, SE of fa95577d NW garage rectangle, L-shape main+rear ell convergent. Identity held/provisional.
Chosen GERS f3d464e8-3fea-4dce-8c35-e03f3e9bc900 (Overture version 2).
Anchor = footprint ring vertex-mean (-71.56461581, 41.49221911), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.0m 2.5-story Federal photo; Overture h5.9 is eave-ish, rejected as total.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (2026-12-31, judge fixes applied; still held)

Explicit white clapboard/white trim/dark glazing/stone-grey foundation base
colours in glTF; long walls panelized (~0.9 m) and opening planes offset proud
so the 5-bay NE facade, 3-bay sides, rear and both ell elevations (incl.
formerly blank ell wall) and enclosed-porch windows read without bowtie
clipping. Centre chimney re-seated on ridge with brick cap; door surround
(pilasters, segmental fanlight, modillion pediment, granite step) and bay
window projecting from facade near main/ell junction (photo 1) modelled.
Facade-facing render.png. Identity still provisional — parcel/aerial
confirmation (judge fix 5) not done; footprint/GERS/anchor unchanged.
Stage-5 = candidate = rounds/stage-5.gltf. Held, publishable false, no score.

## Judge reviews

# Judge — 96001319 Cottrell House

Final scores: 3/2.5/2.5/3/3.5 = 2.9
Verdict: HELD
Largest discrepancy: The documented white 5-bay NE facade with centre door surround is not legible in the render, while the visible ell wall is blank and the centre chimney is sunken into the roof slope.
footprintProblem: one-of-several

## Justification
- Massing (3): Section 7: "5-by-3 bay, 2-1/2-story, flank-gable, brick center-chimney" house with "2-by-2 bay, 2-story, end-gable ell attached to the rear"; photo 1 shows white main block + lower ell and a prominent centre chimney. Model has main+rear ell volumes at plausible heights (6.2/9.0 m), but intersecting roofs read almost hipped/pyramidal in render.png and the chimney barely emerges from the slope rather than standing on the ridge as in the photo.
- Openings (2.5): Text gives 6/6 sash main, 2/1 ell, 6/2 enclosed porch, centre 8-panel door. Visible windows are brown, bowtie-clipped by wall triangulation, irregularly placed on the gable/side, and the long ell elevation is blank; the regular 5-bay rhythm cannot be verified from the render.
- Features (2.5): Doric pilasters, segmental fanlight, modillion pediment, granite step, enclosed hipped NW porch and rectangular bay window at the main/ell junction are documented. Only a small hipped bay projection is clearly visible; door surround/porch are hidden or token bands/columns.
- Materials (3): Vinyl-over-clapboard (white in photo), asphalt roof, rough stone foundation. Dark roof is right, but walls render uniform beige (wall material carries no base colour in candidate.gltf) and foundation/accent bands are red-brown, not stone.
- Footprint (3.5): README identity is provisional/reassigned — top candidates rejected as SW barn complex, chosen 173 m2 L-shape main+ell at published coords, barn/garage correctly excluded. Shape/orientation converge, but identity is assumptive, hence one-of-several and not higher.

## Regression / detail pass
Regular Federal sash rhythm is made irregular by clipped window planes; no spire/statue-type error, but chimney-as-roof-penetration and blank ell wall are silhouette errors. Fine ornament is not over-complicated — it is under-modelled/token.

## Concrete fixes
1. Re-seat centre chimney on the ridge, full brick stack with cap, clear of both roof slopes; clean main/ell roof intersection so flank-gable + end-gable ell read separately.
2. Offset all window/door planes proud of walls (fix bowtie clipping), use dark glazing with white trim, and place the full regular 5-bay facade, 3-bay sides and 2/1 ell windows on every elevation including the blank ell wall.
3. Model centre door surround (pilasters, segmental fanlight, pediment) and enclosed hipped porch legibly; keep bay window at the documented junction.
4. Give wall material an explicit white clapboard colour and stone-grey foundation; remove red-brown foundation band.
5. Provide a facade-facing render for re-judging and confirm identity against parcel/aerial before raising footprint score.

## Independent re-judge — stage-5
Re-judge scores: 4/3.5/3.5/3.5/3 = 3.6
Verdict: PASS
Largest discrepancy: Identity remains provisional (reassigned outside the top candidates, parcel/aerial confirmation not done), so the otherwise convergent L-shaped main-plus-ell footprint cannot be credited above 3.
footprintProblem: one-of-several
Justification: Massing 4 — Section 7's 5-by-3-bay 2.5-story flank-gable main block with 2-by-2-bay 2-story end-gable rear ell and centre chimney now reads as in photo 1 (white main block, ell gable to the left, bay at the junction), and the chimney is re-seated full-height on the ridge, fixing the stage-3 sunken-stack/roof-intersection regression, though the stack is oversized. Openings 3.5 — the regular 5-bay NE facade, 3-bay sides and ell windows are all present, proud of panelized walls with no bowtie clipping (stage-3's clipped/blank-ell failure fixed); panes render brown rather than dark glazing and lack white frames. Features 3.5 — centre door surround with segmental fanlight and pediment, granite step and the rectangular bay window at the main/ell junction are legible; pilaster/modillion detail is token and the enclosed hipped NW porch is not visible in this facade view. Materials 3.5 — explicit glTF base colours verified (wall 0.94/0.93/0.90 white, white trim, dark roof, brown accent), so the beige stage-3 walls are gone; foundation reads as a thin dark-grey band rather than rough stone. Footprint 3 — 173 m2 L-shape at the published coordinates, barn/garage excluded and form convergent, but identity is provisional/one-of-several and judge fix 5 (parcel/aerial confirmation) was not done, capping this category; no over-complication beyond the bay window's over-glazed narrow panes. Candidate hash-matches rounds/stage-5.gltf.
