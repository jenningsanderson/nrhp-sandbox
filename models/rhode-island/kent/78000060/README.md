---
nrhp_ref: '78000060'
name: Stephen Allen House
state: rhode-island
county: Kent
city: West Greenwich
address: Sharp St.
gers_id: 180434a0-3a30-4f28-9f88-a86cc1852d98
overture_version: 4
status: held
lon: -71.69102533750001
lat: 41.644497799999996
eave_height_m: 3.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000060
sculpt: sculpt.py
anchor:
  lon: -71.69102533750001
  lat: 41.644497799999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006ab702af3bec51c0c52c6ae67fd24440535e2ba13bec51c02ba226fa7cd24440cbf6216f39ec51c07396a3117dd244401ef57c7239ec51c01f7ea3c27dd24440a80cd24238ec51c0d7b738cf7dd244405425805138ec51c0eeed96e480d2444054da2ca839ec51c00b3554d680d24440367c66a439ec51c0e2a139fc7fd244406ab702af3bec51c0c52c6ae67fd24440
  bbox:
  - -71.6911428
  - 41.644439
  - -71.6909339
  - 41.6445585
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: c5aa9676-f30b-4178-88e5-62e58fc1d84d
  judge_agent: b5b6f7d0-724d-447c-a049-968aa57275e5
  fix_agent: 49e82177-ba9c-47ff-b031-b377dcaa5c06
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000060 — Stephen Allen House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000060.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1787 timber-framed gable-roofed 1.5-storey, five bays wide/two deep, central chimney (granite to ridge, brick above), granite-block foundation; clapboards long overlaid with shingles (photo 1).
- South entrance altered c.1830 Greek Revival with narrow sidelights; eastern 1.5-storey gabled ell, end chimney, recessed porch on square piers sheltering second entrance; 1-storey sun room north of ell not visible from street.
- No eaves cornice/fascia; simple window frames; four narrow peaked dormers in north roof slope, semicircular bay on north side.

## Match decision

Chosen candidate 0 (180434a0) score 27.3 dist 12.7m area 173.1m2: nearest footprint <=25m, assumptive flagged; L-plan (west main block + east ell extending north to sun room) converges with Section 7/photo 1. Rejected farther neighbours (55-112m).
Chosen GERS 180434a0-3a30-4f28-9f88-a86cc1852d98 (Overture version 4, area 173.1m2).
Anchor = footprint ring vertex-mean (-71.69102533750001, 41.644497799999996), never the NRHP
point (-71.69129528099995, 41.64447001800005). Mapillary panorama search was
checked where identity was in doubt (Greene/Bowen: 0 panoramas in radius, so
no Mapillary imagery used; no attribution owed).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.3m /
   total 6.6m from documented storeys/form and photos
   (Overture height: 3.95292592048645).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text.

## Stage 5 (fix round, 2026-12-30)

Judge HELD 3.20; largest first: split the eastern ell proper (south, lower
ridge 5.0 m) from the 1-storey north sun room with its own shallow shed roof,
and rebuilt the porch as a recessed deck on square piers with capitals
sheltering the ell entrance (granite steps). Sidelights moved to flank the
south door; centre chimney granite-grey below ridge / brick above, ell
chimney brick, granite-grey foundation; ell east + sun-room north + north-bay
windows added. Regression: plan bbox unchanged, dormers/windows regular.
`rounds/stage-5.gltf` = candidate, verified with `~/.local/bin/uv run python
sculpt.py`; re-rendered `judge-render.png`. Awaiting independent re-judge;
no new score claimed, front matter unchanged.

## Judge reviews

# Judge review — 78000060 Stephen Allen House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 text + photos in cache-kent-4 and `judge-render.png` rendered
from `candidate.gltf` with `pipeline/render_gltf_png.py`; `README.md` and
`sculpt.py` read. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Note: judge renderer shows textured wall material as beige (it ignores
baseColorTexture); materials scored from sculpt.py WALL/TEXTURE values.

Final scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Eastern ell and 1-storey north sun room are merged into one full-height gabled block with a flat-slab porch, so the photographed recessed porch/second entrance and lower sun-room step do not read
footprintProblem: assumptive

## Per-category justification

- Massing/roof 3.5/5: 1.5-storey five-bay main block (u -9.7..1.4, eave 3.3/ridge 6.6 m), eastern gabled ell, central + ell-end chimneys and four north dormers match Section 7/photo 1 (southwest view). Deduction: ell walls run full height to v 6.5, absorbing the documented 1-storey sun room north of the ell; ell ridge 5.4 m is close to main ridge, flattening the photographed hierarchy.
- Openings/bays 3/5: South five-bay rhythm (4 windows + central door), north 3 windows, west-end 2 and ell door/window are regular and correctly placed. Deductions: Greek Revival sidelights are not at the door (two trim strips sit at u -8.6/-7.8, away from door at u -4.2); ell east/north elevations are blank; semicircular north bay is a plain cylinder with no windows.
- Features 3/5: Four narrow peaked north dormers, north bay, porch columns and door hood present. Deductions: porch is a flat roof slab on round columns projecting south, not the recessed porch on square piers in photo 1; no granite steps distinction; chimney caps plain.
- Materials/color 3/5: Shingle texture with taupe wall (0.62,0.55,0.45) and dark roof fits shingle-over-clapboard photo; dark foundation band present. Deduction: both chimneys use near-black accent, not granite-to-ridge/brick-above (centre) as documented; trim is generic cream.
- Footprint fit 3.5/5: Model rectangles exactly fill the L footprint (u -9.7..7.5, v -6.2..6.5; notch at u 1.4..7.5/v -6.2..-4.0 respected, porch slab alone projects ~1.45 m south of ell). Fit is good; the problem is identity confidence, not plan shape.

## Identity assessment

Assumptive nearest footprint (12.7 m, score 27.3) but L-plan main+ell+north arm converges with Section 7/photo 1 and neighbours are 55-112 m away; identity provisional, not contradicted. Keep anchor verified:false.

## Regression/detail check

Stage 1 massing -> 2 openings/dormers/bay -> 3 bands/porch: no regression; windows stay regular rectangles, no irregular/overlapping complexity. Silhouette detail correct: dormers + chimneys, no invented spire/finial/signage. X/bowtie shading on some windows is the isometric renderer's triangulation, not modelled geometry.

## Concrete fix instructions (fix round)

1. Split ell at sun-room junction: lower 1-storey north block with its own shallow roof, ell proper south of it.
2. Rebuild porch as recessed porch on square piers sheltering ell entrance; move sidelights to flank south door.
3. Recolour centre chimney granite below ridge/brick above; add windows to north bay and ell east wall.

## Re-judge (stage-5, independent, 2026-12-30)

Independent re-judge (did not sculpt stage-5). Evidence: prior JUDGE/README/
sculpt.py, nomination Section 7 + photos in cache-kent-4, `judge-render.png`;
candidate.gltf hash-identical to rounds/stage-5.gltf. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Scores are
massing/openings/features/materials/footprint. Renderer ignores
baseColorTexture (walls beige); materials scored from sculpt.py values.

Re-judge scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Porch roof is still a flat slab on the recessed deck and
the assumptive identity remains provisional, though plan/form now converge
footprintProblem: assumptive

- Massing/roof 4/5: Ell proper (ridge 5.0 m) now split from the 1-storey north
  sun room with shallow shed roof; hierarchy vs main ridge 6.6 m reads as
  photographed. Four north dormers and both chimneys retained.
- Openings/bays 3.5/5: Sidelights now flank the south door; ell-east, sun-room
  north and north-bay windows added; five-bay rhythm regular on all elevations.
- Features 3.5/5: Recessed porch deck on square piers with capitals sheltering
  the ell entrance, granite steps, peaked dormers, semicircular bay. Deduction:
  flat porch-roof slab, plain chimney caps.
- Materials/color 3.5/5: Shingle taupe wall, centre chimney granite-grey below
  ridge / brick above, ell chimney brick, granite-grey foundation bands.
- Footprint fit 3.5/5: All three wall rectangles 100% inside the L footprint
  (checked against footprint polygon in sculpt frame); porch deck alone
  projects south, recessed behind the main front. Identity still assumptive.
- Regression/detail: Stage-3 -> 5 plan bbox essentially unchanged (depth
  -0.05 m); windows/dormers stay regular rectangles, no over-complication, no
  invented spire/finial/signage. X shading is renderer triangulation.
