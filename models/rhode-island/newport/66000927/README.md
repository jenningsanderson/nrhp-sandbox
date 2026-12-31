---
nrhp_ref: '66000927'
name: Touro Synagogue National Historic Site
state: rhode-island
county: Newport
city: Newport
address: 85 Touro St.
gers_id: a70db198-7ffd-4756-8fc2-147367f7501e
overture_version: 3
status: finished
lon: -71.3119226
lat: 41.4894849
eave_height_m: 8.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000927.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000927.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000927
sculpt: sculpt.py
anchor:
  lon: -71.3119226
  lat: 41.4894849
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000094b65d0df5d351c0bc3e73d6a7be4440ca8168f7f5d351c0694018d3a7be4440e7df2efbf5d351c0268dd13aaabe4440466f021df7d351c03ecf9f36aabe4440f370a719f7d351c01542bdcfa7be444057d7570df8d351c0c24362cca7be4440469a7807f8d351c094b7c8e2a3be4440b8191307f5d351c02372b0eda3be444094b65d0df5d351c0bc3e73d6a7be4440
  bbox:
  - -71.3120149
  - 41.4893764
  - -71.3118303
  - 41.48957
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 783ccb3d-2719-4799-9c8f-a91d703a1657
  judge_agent: 6d30f998-e2da-467f-b2d9-0ae56d16aea7
  fix_agent: 0511d4dc-6a03-47ab-ad1b-38e8f9d36cf9
  rejudge_agent: c231b3f6-3748-4bb8-9044-2e8ac061c311
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000927 — Touro Synagogue National Historic Site

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Rounds regenerated on the rematched footprint (stage-1 massing, stage-2
openings/portico, stage-3 materials); candidate = stage-3, md5 beec8573cf8f695a5e0c82446da1814b,
verified standalone exit 0 and hash-equal 2026-12-31. Facade renders verified:
south portico front, north ell with chimney, arched Palladian windows.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Rematch + re-sculpt only — awaiting independent re-judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'hipped slate roof, a modillion cornice, a center pedimented portico with Ionic columns, and arched Palladian windows'; 'exterior brick walls are painted yellow ochre; doors and window frames painted brown'; 'attached ... two-story ell'; built 'on an acute angle to the street'. Photo looking east: main block right with portico and tall arched windows, lower ell left, chimney on ell.

## Match decision

REMATCHED 2026-12-31 after independent judge confirmed WRONG BUILDING
(footprint fit 1): the previously chosen GERS e19eadf8-92eb-4a02-883c-
a64af0e7c019 is the Levi H. Gale House (71000022, 89 Touro St) -- Overture
name 'Levi H. Gale House', clean 15.4-15.8 m square (Gale nomination: 'fifty
feet square'), edges bearing ~10/100 deg aligned to the Touro St grid, no ell
notch, duplicate-claimed by 71000022. It is NOT reused here; the NRHP locator
point falling inside it is a locator error.
Rematch search: full Overture candidate pool (overture-ri-candidates.json,
release 2026-12-16.0) around Touro St + stored candidates in
rhode-island-matches.json. The stored top candidates west of Gale
(233df012/8a851025/ae3eafd0, 61-87 m2, grid-aligned) do not fit the
documented acute-angle L-plan. Chosen GERS
a70db198-7ffd-4756-8fc2-147367f7501e (version 3, area 248 m2, sources
OpenStreetMap + Microsoft ML Buildings), across Touro St NE of the Gale
House (synagogue opposite Gale, per Gale nomination): cardinal plan, edges
bearing ~89/179 deg -- acute ~10 deg to the 10/100 street grid, exactly the
documented 'acute angle to the street' Ark-east orientation -- decomposing
as main block 15.3x13.2 m + north ell 5.8x8.1 m, matching HABS overall
dimensions (main about 45x39 ft, north wing 28x16 ft). Published synagogue
coordinates 41.48944,-71.31194 fall inside the main block. No other pool
footprint within 250 m fits the acute-angle + ell evidence.
Anchor = footprint ring vertex-mean (-71.31192263, 41.48948490), never the
NRHP point. Coordinator: index.yaml duplicate-GERS claim on e19eadf8 must be
cleared for 66000927 (Gale 71000022 keeps it) and this GERS recorded instead;
index not edited by this fix agent (scope).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor on every
   material, panelized walls/roofs, opening planes proud of walls.
Heights: eave 8.6 m, total 11.0 m — 2-story synagogue + ell from nomination/photo; Overture h6.4 low.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks. Held, publishable false, awaiting independent judge.

## Judge reviews

# JUDGE — 66000927 Touro Synagogue National Historic Site (Newport tranche N3, independent judge)

Final scores: 3.5/3.5/3.5/4/1 = 3.10
Verdict: HELD
Largest discrepancy: Chosen footprint is the Levi H. Gale House (89 Touro St), not the synagogue: synagogue form is modelled on the neighbour's square footprint.
footprintProblem: wrong-building

Scores are Massing/Openings/Features/Materials/Footprint-fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Method: candidate hash verified = rounds/stage-3.gltf; README match/evidence and nomination Section 7 + photos in cache-newport-3 read; own z-buffer renders at az 0/90/180/270 + iso 35/215 (cache-newport-3/judge-renders/66000927-z.jpg) compared with nomination photos. Judge did not sculpt this model.

IDENTITY CONCLUSION — WRONG BUILDING. Evidence: (1) Overture name of chosen GERS e19eadf8-92eb-4a02-883c-a64af0e7c019 is 'Levi H. Gale House', and the identical GERS/footprint WKB is also claimed by 71000022 Gale House in this county tree — duplicate claim, one must be wrong. (2) Footprint decoded from README WKB: a clean 4-vertex square, sides 15.4-15.8 m, bearings ~10/100 degrees (aligned to the Touro St grid), area 240.3 m2, no ell notch. Gale nomination: 'frame building, fifty feet square' (15.2 m) — exact match incl. porches. (3) Touro nomination: main block built 'on an acute angle to the street' with an attached two-story ell — its plan is rotated off-grid and L-shaped, which this grid-aligned square cannot be. (4) NRHP point-in-footprint is therefore a locator-point error, not identity evidence. Candidate hash = rounds/stage-3.gltf (md5 8cd7d01a...).
The model itself, judged as a synagogue form: massing 3.5 (main block + lower ell, hipped roofs, ell chimney, but stretched to fill the 15.5 m square), openings 3.5 (3 tall arched Palladian windows over 2, ell rectangular windows; one side elevation blank), features 3.5 (centre pedimented Ionic portico present, modillion cornice only a band), materials 4 (yellow-ochre walls, brown trim/doors, slate roof — exactly as nomination), footprint fit 1 (wrong building; acute-angle plan and ell footprint not represented; placement puts the synagogue on the Gale House parcel at 89 Touro St).
Stage-5 fix list: (1) REMATCH — find the synagogue's own footprint (acute-angle main block + ell, 85 Touro St) in latest Overture or record no-footprint; do not reuse e19eadf8, which belongs to 71000022; (2) re-sculpt rooted in that rotated plan; (3) fix index/README duplicate-GERS claim. No geometry tweak can pass this candidate.

## Independent re-judge — stage-5 (stage-3 rematch for Touro)

Re-judge scores: 3.5/3.5/3/4/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Arched Palladian windows are plain single arches without Palladian subdivision, and the centre portico pediment/columns are crude (low pyramid cap, plain posts).
footprintProblem: none

Candidate = rounds/stage-3.gltf (stage-3 rematch), md5 beec8573cf8f695a5e0c82446da1814b, hash-equal verified.
Method: candidate md5 verified hash-equal to claimed round; README evidence/match read; nomination Section 7 text + photos in cache-newport-3 read/viewed; own C z-buffer facade renders az0/90/180/270 + iso35/215 (cache-newport-3/rejudge-renders/66000927-rejudge.jpg) compared with photos/text. Judge did not sculpt these models. Scores Massing/Openings/Features/Materials/Footprint-fit; PASS bar mean>=3.5, none<3, footprint>=3.
REMATCH VERIFIED: sculpt.py/README primary GERS is a70db198-7ffd-4756-8fc2-147367f7501e v3; wrong Gale GERS e19eadf8-92eb-4a02-883c-a64af0e7c019 appears only in rematch history and is not reused as this building's footprint (71000022 keeps it; coordinator must still clear any stale index duplicate claim). Footprint decoded from sculpt outline: 248 m2, 8-vertex L-plan, edges bearing ~89/179 deg (cardinal, acute ~10 deg to 10/100 Touro St grid, as nomination 'acute angle to the street'), decomposing main block 15.3x13.2 m + north ell 5.8x8.1 m vs HABS main about 45x39 ft (13.7x11.9 m) and north wing 28x16 ft (8.5x4.9 m) — close, main somewhat large. Published coordinates 41.48944,-71.31194 tested point-in-polygon inside the main block.
Massing/roof 3.5: main block + lower attached two-storey north ell, hipped roofs, ell chimney; roofs steeper/taller than photo's low hips.
Openings/bays 3.5: south front 3 arched over 2 flanking portico, east/west 3+3 arched, ell rectangular sash and door; Palladian subdivision absent.
Features 3: centre pedimented portico present on south front, modillion ticks/cornice band, belt course; Ionic detail and pediment form crude.
Materials 4: yellow-ochre walls, brown doors/frames, slate roof exactly as nomination.
Footprint fit 3.5: model rooted in rematched acute-angle L footprint and fills it; main block oversize vs HABS dims keeps this below 4.
