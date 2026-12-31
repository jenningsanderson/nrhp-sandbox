---
nrhp_ref: '100012310'
name: John Bliss House
state: rhode-island
county: Newport
city: Newport
address: 2 Wilbur Avenue
gers_id: e85d4a6e-b4bf-4b9c-a6be-9beb188350fe
overture_version: 2
status: finished
lon: -71.3020018
lat: 41.4997438
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012310
  nomination_ri: https://preservation.ri.gov/sites/g/files/xkgbur406/files/2025-04/NEWP_BlissHouse_NR%20DRAFT_PHOTOS_WEB.pdf
  note: NPS pdfhost placeholder; RIHPHC draft nomination+photos used
sculpt: sculpt.py
anchor:
  lon: -71.3020018
  lat: 41.4997438
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003523282353d351c087866aeff8bf44406fbfd76b55d351c063827577f8bf444093dd712f55d351c0ff0af4e4f5bf44407c73c98253d351c00b9f083df6bf4440f91ee4ab53d351c0813ffcfcf7bf4440d6ecdc0f53d351c099afdc1cf8bf44403523282353d351c087866aeff8bf4440
  bbox:
  - -71.3020887
  - 41.4996916
  - -71.3019447
  - 41.4997844
publishable: true
held_reason: null
footprint_problem: none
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
  sculptor_agent: 00071ee5-dfa5-41e7-835f-c47b7339687d
  judge_agent: 2f041b42-80c2-4648-b493-cacfbde77c4f
  fix_agent: 7d766dc9-3053-4688-92e0-c7bb7c0075ce
  rejudge_agent: 2406fe32-fb44-47f3-b3ce-097efca38933
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012310 — John Bliss House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by standalone rerun (hash equality) 2026-12-31. Rendered facade-facing
(`render.png`) and compared with nomination photos/text. **Sculptor only —
awaiting independent judge; no score/verdict claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

ca.1680-1715 stone-ender, 2.5-story four-bay-wide two-bay-deep, '29 feet (north to south) by 30 feet (east to west)', side-gambrel asphalt roof, painted clapboard west facade, unpainted shingles south/east, north stone-end chimney mass with beehive oven, large T-shaped brick stack above gambrel peak, raised fieldstone foundation, main entrance northernmost west bay with Doric pilasters/segmental pediment/5-light transom, 12-over-12 sash, small east rear addition.

## Match decision

Chosen e85d4a6e v2 score90 point-in-footprint area83.0m2; documented 8.8x9.1m plan inset in footprint.
Chosen GERS e85d4a6e-b4bf-4b9c-a6be-9beb188350fe (Overture version 2, 2026-12-16.0).
Anchor = footprint ring vertex-mean (-71.30200183, 41.49974383), never the NRHP point.

## Model / stages / heights

1. Massing from Overture footprint plan/orientation and documented form
   (documented size inset/centred where footprint is merged/oversize).
2. Openings/features from Section 7 + photos (see evidence); opening planes
   proud of panelized walls, subdivided glazing.
3. Materials/refinement: explicit documented `baseColorFactor` on every
   material (wall/roof/accent/trim) in `sculpt.py`; eave 5.4 m,
   total 8.6 m from documented stories/form.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament
is bands/blocks; lettering is a plain band/tablet, not modelled text.
Held, publishable false, awaiting independent judge.

## Stage 5 (judge fix round, 2026-12-31)

Roof rebuilt as single side-gambrel prism (panelized slopes, correct gambrel end profiles north stone/south shingle); stone end and beehive oven in stone-grey trim with oven opening, T-plan brick stack (accent=brick, glazing=weathered-shingle roof mat); white painted clapboard west, weathered shingle south/east/addition, fieldstone foundation; segmental pediment (stepped arc), Doric pilasters, 5-light transom. Near-black slabs eliminated.
Candidate = `rounds/stage-5.gltf`, verified standalone rerun hash equality; rendered and compared with nomination photos/text. Held pending independent re-judge; no score claimed.

## Stage 7 (stage-5 re-judge fix round, 2026-12-31)

Gambrel end profiles true (roof overhang trimmed to ends, white bargeboards tracing both gambrel breaks north/south); stone end narrowed to chimney mass with stone coursing/quoins, weathered-shingle flanks proud either side with corner boards/courses; T-plan brick stack enlarged to documented scale with cap; glazing contrast restored (dark asphalt/glazing vs pale shingle); east addition fenestrated.
GERS/footprint/anchor unchanged. Candidate = `rounds/stage-7.gltf`, verified
standalone rerun (`python3 sculpt.py`, no args) byte-identical, sha256
`b4741f4adcc414d9b81270a0e9ba17f170ea2f54b7b933d0ffa3e4abb6cfbcff`. Facade/4-azimuth render in `render.png`, compared with nomination
photos/text and stage-5 judge renders. Held pending independent re-judge;
no score claimed.

## Judge reviews

# Judge review — 100012310 John Bliss House (Newport tranche N2, independent judge)

Final scores: 2.5/3/2/2/3.5 = 2.60
Verdict: HELD
Largest discrepancy: Stone end and beehive oven are near-black slabs; gambrel roof geometry is overlapping sheds/gable
footprintProblem: none

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.

Method: candidate.gltf sha256 verified equal to rounds/stage-3.gltf. Read README match/evidence and nomination Section 7/photos in cache-newport-2 (RIHPHC substitutions where NPS pdfhost was placeholder). Own z-buffer renders at azimuths 0/90/180/270 in cache-newport-2/judge-renders/100012310-judge.png, compared with photos; 66000014/66000015 rendered first by judge (sculptor renders had timed out). Regression/detail check: window regularity, silhouette vs text/photos, invented features.

## Identity / match
Identity confident: point-in-footprint, documented 29x30 ft plan inset in 83 m2 footprint.

## Justification
West 4-bay facade with offset door and regular sash, east addition and raised foundation are recognisable. But side-gambrel is not a clean gambrel profile (shed planes plus central gable and floating gable-end panels), north stone end covers full width in accent near-black instead of fieldstone flanked/overhung by unpainted shingles, beehive oven is a black cylinder, T-shaped brick stack is a black box, and painted clapboard west vs shingle south/east distinction is absent (uniform beige). Door pediment is a slab, no Doric pilasters/transom.

## Stage-5 fix list
- Rebuild roof as single side-gambrel prism with correct end profiles.
- Fieldstone grey-brown stone end with shingle flanks above/beside; beehive oven in stone, T-plan brick stack.
- White painted clapboard west, weathered shingle south/east, segmental pediment + pilasters + 5-light transom.

## Stage-5 re-judge — 100012310 John Bliss House (Newport tranche N2, independent re-judge, 2026-12-31)

Final scores: 3/3/3/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Gambrel end profiles still read hip/pyramidal and stone end remains a full-width grey slab; glazing now low-contrast against shingle walls
footprintProblem: none

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 8cb6cb138dceef15... verified equal to rounds/stage-5.gltf; stage-1/2/3/5 present, README stage-5 notes present. Read JUDGE history/fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 3 (top) vs stage 5 (bottom), in cache-newport-2/judge-renders/100012310-stage5-rejudge.png; regression/detail check vs stage 3 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Fix completeness: near-black slabs eliminated, roof is a cleaner single prism with a visible gambrel break on the long slopes, white clapboard west vs weathered-shingle south/east, stone-grey beehive oven with opening, brick T-stack, segmental pediment/pilasters/transom present at az270. Incomplete: end elevations (az0/180) still read as hip roofs over triangular gable panels rather than a crisp side-gambrel profile, stone end covers the full width with no shingle flanks/overhang reading, oven is a plain cone-capped cylinder, T-stack is small at the ridge not a large stack, east addition blank. Regression vs stage 3: window regularity retained but glazing (roof material) is now nearly the same tone as shingle walls, so south/east openings lose contrast - a materials/openings regression. Identity/footprint confident, FP 3.5. Next: sharpen gambrel end profile, flank stone end with shingles, enlarge T-stack, restore dark glazing distinct from shingles.

## Independent re-judge — stage-7 — 100012310 John Bliss House (Newport tranche N2, independent re-judge, 2026-12-31)

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Stone-end coursing reads as regular horizontal bands and beehive oven remains cone-capped cylinder
footprintProblem: none

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 b4741f4adcc414d9... verified equal to rounds/stage-7.gltf and to README stage-7 sha256; stage-1/2/3/5/7 present, README stage-7 notes present. Read JUDGE history/stage-5 fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 5 (top) vs stage 7 (bottom), in cache-newport-2/judge-renders/100012310-stage7-rejudge.png; regression/detail check vs stage 5 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Gambrel end profiles now true with white bargeboards tracing both breaks az0/180 (no hip/pyramidal read), stone end narrowed to chimney mass with coursing/quoins and weathered-shingle flanks proud either side az180, T-plan brick stack enlarged with cap, dark asphalt/glazing contrast restored vs pale shingle/clapboard, east addition fenestrated az90. Regression vs stage 5: none; window regularity retained.
