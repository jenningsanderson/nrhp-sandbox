# 100001392 Montana Aeronautics Commission Operations Historic District — sculpting candidate (rebuild from scratch, tranche A)

2630 Airport Rd., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/100001392.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 689 triangles, 107104 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/100001392.pdf` / `.cache-nrhp-photos/100001392.pdf`
and viewed (contact sheets) where digitized. Photos PDF endpoint returned 1,965-byte PNG placeholder; photographs embedded in Text PDF pp.56-71 rendered/viewed instead.
- "consists of two contributing buildings and one noncontributing building"
- "one-story, irregularly-shaped Modernist style building with a flat roof with deep eaves over the banks of windows"
- "lower L-shaped wing to the front, which houses the offices; a taller L-shaped element to the rear"
- "slightly V-shaped, open, concrete screen wall"
- "pentagon-shaped flat-roof overhang"
- "Three round metal posts"
- "bank of eight one-over-one-light windows"
- "deep overhang with exposed rafters and a wood fascia"
- "hangar bay on the west end is high"
- "central portion on the south facade has sliding doors that fold into one another"
- "bricks are oversized, a deep red color, and have a combed or striated finish"
- "garage, located 70' south of the main building"
- "35' x 85' building"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001392.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001392.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001392
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `21366810-88e0-4bf4-91d7-600c119d70d4`, confidence high, provisional False.
- Sculpt origin (anchor): lon -111.99315398333333, lat 46.602483299999996
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=True, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-17.11, 37.36],
  y[-11.4, 8.43]; ring embedded in `sculpt.py`.
- Footprint mismatch: MAJOR district incompleteness: nomination is a district of two contributing buildings (operations building + 1965 garage 70 ft south) and one noncontributing storage building; the GERS footprint is the operations building only (54.5x19.8 m irregular). Model is that building rooted in the footprint; garage and storage omitted rather than fabricated at guessed offsets, so the district is incomplete in this single-model join. Screen wall/pentagon canopy project west of footprint as photographed.

## What improved each round
- Iteration 1 (massing/roof): Three flat-roof components at 3.5/4.7/6.5 m rooted in irregular footprint, V screen wall + pentagon canopy west.
- Iteration 2 (openings/features/materials): Bank of eight office windows, west entry+sidelight, conference entry, south folding hangar doors, north corrugated doors, east steel window.
- Iteration 3 (sculptor refinement): Three canopy posts, plain brass emblem disc, deep-eave fascia bands, roof units.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Photos PDF endpoint returned a 150x90 PNG placeholder (not a PDF, 1965 bytes); photographs pp.56-71 embedded in the Text PDF were rendered and viewed instead. Labelled, not text-only.
- Garage (contributing) and storage (noncontributing) omitted: separate buildings outside GERS footprint (see footprintMismatch).
- Heights photo-proportioned: office eave 3.5 m, conference parapet 3.9 m, lower hangar 4.7 m, taller hangar 6.5 m; Overture area-default 5.0 m replaced.
- Massing is rectilinear blocks unioned to approximate the irregular footprint; angled west entry endwall simplified, screen wall/canopy outside footprint.
- Hangar door panel counts/steel-window lights simplified; brass emblem is a plain disc, no lettering/logo fabricated.
- Roof units/vents approximate from photos.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Added the contributing 1965 garage documented 70 ft south of the operations building at its documented 35x85 ft size (east-west alignment labelled inference; text gives offset+dims, no surveyed tie), with flat roof, fascia and segmented garage doors N+S; deep-eave overhang slabs + exposed rafter tails on the operations building. Noncontributing storage building still omitted (no dims/offset in evidence) rather than fabricated, so district completeness is improved but not claimed complete. `candidate.gltf` is now stage 5; `iteration-5.png` rendered. Models-by-gers/index.yaml untouched.
