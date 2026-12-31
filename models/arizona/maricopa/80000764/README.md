---
nrhp_ref: '80000764'
name: Vienna Bakery
state: arizona
county: maricopa
city: Tempe
address: 415 S. Mill Ave.
gers_id: 8a45e318-0e01-45e1-b8ce-d89b7a60f7d1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9390272
lat: 33.42679439
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000764
sculpt: sculpt.py
anchor:
  lon: -111.9390272
  lat: 33.42679439
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000030000001400000098d244e91cfc5bc0e000e951a7b64040092f66f01cfc5bc0f2576da3a6b64040fddcd0941dfc5bc0f2576da3a6b64040fddcd0941dfc5bc0b1266085a5b6404062e75c401efc5bc0f9ecca78a5b64040262bd0381efc5bc06366fa809bb64040085740a11efc5bc0ab2c65749bb640405b559ba41efc5bc09290ed2186b64040f30cd06c0dfc5bc056a64ef685b64040529f3fc80dfc5bc059b9bcdea2b640402096cd1c12fc5bc0772e8cf4a2b640402096cd1c12fc5bc0520ababda4b640407db7d49c17fc5bc0520ababda4b640401146fd3f18fc5bc02f90fbb1a4b640401146fd3f18fc5bc0229a8a9ea5b64040ffd76fdc18fc5bc0ff4ddeb6a5b640403b94fce318fc5bc063cb97bca6b640401717a29e19fc5bc063cb97bca6b640403aa869bc19fc5bc0e000e951a7b6404098d244e91cfc5bc0e000e951a7b64040090000009f6a3ef81afc5bc0e9d2bf2495b640401294ec2216fc5bc04e0efa2d95b64040df7bc91011fc5bc0b449343795b640404bbcf20f11fc5bc073ea14f593b6404003df7e0a11fc5bc0bece97288cb640400140040b16fc5bc059935d1f8cb64040c3cdf3f11afc5bc0f45723168cb64040e02bbaf51afc5bc080b8ab5791b640409f6a3ef81afc5bc0e9d2bf2495b640400e000000453646a11bfc5bc0fac4f0c7a3b64040399cf9d51cfc5bc0accb84baa3b64040d377c8de1cfc5bc00481dfd0a5b6404039fbb9571cfc5bc016bebed6a5b64040f7393e5a1cfc5bc05d6a847ea6b6404058d581621afc5bc0109f2a95a6b6404064f668601afc5bc0875ffb13a6b64040a0cc9ab319fc5bc0c31b881ba6b6404005f1cbaa19fc5bc053245f09a4b6404087fa5dd81afc5bc0052bf3fba3b640408d2d5ff21afc5bc08951c6aea3b64040875682201bfc5bc0ac6f6072a3b640400430af6d1bfc5bc0b2a2618ca3b64040453646a11bfc5bc0fac4f0c7a3b64040
  bbox:
  - -111.9393703
  - 33.4259632
  - -111.9383194
  - 33.4269812
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000764 — Vienna Bakery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: one-story brick commercial 26x70ft, faces west, 1928 Mission Revival stucco facade, 3 round arches (centre double door, flanking windows), tile cap, ceramic tile to sill. City of Tempe survey: extant, restored 1980. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `8a45e318-0e01-45e1-b8ce-d89b7a60f7d1` v2, score 90.0, dist 0.0 m,
area 8138.1 m², sources OpenStreetMap, USGS Lidar. score90 point-in Tempe Mission Palms 8138m2 merged hotel polygon - wrong as whole; merged-shrink documented 7.9x21.3m at NRHP point, identity_held.
Anchor = footprint ring vertex-mean (-111.93902720, 33.42679439), never the NRHP
point (-111.93887176899995, 33.42608350000006). Held/identity flags: identity_held merged footprint; documented-dims shrink flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `stucco`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 4.6 m / total 5.4 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): blank signage panel and awnings, stepped Mission parapet, tile to sill, pale flat roof, invented side windows removed; footprint cap unfixable. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 80000764 Vienna Bakery

Scores: 3.5/3.0/2.5/3.0/2.5 = 2.90
Verdict: HELD
Largest discrepancy: model sits in 8138m2 merged hotel polygon far from anchor; signage/awnings/storefront rhythm of photo absent
footprintProblem: merged

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 1-storey 26x70ft, west Mission Revival stucco facade, 3 round arches, tile cap, ceramic tile to sill; photo shows signage and awnings. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: documented narrow long block correct in isolation.
- Openings: 3 facade arches correct; invented arched side windows on likely party/side walls, rear generic.
- Features: tile-cap and sill slabs only; lettering not modelled (acceptable) but awning/sign band and curvilinear Mission detail missing.
- Materials: pale stucco correct; whole flat roof terracotta, tile should be cap only.
- Footprint: merged hotel polygon wrong as whole, shrink at NRHP point offset ~82m from anchor, identity_held; below pass footprint.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.0/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: model offset far from anchor inside 8138m2 merged hotel polygon (z 74-83m in local frame)
footprintProblem: merged

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Blank signage panel, awnings, stepped Mission parapet and tile-to-sill now present on front (opposite render); invented side windows removed, stucco palette correct, flat roof paler/striped. Three-arch storefront rhythm still panelised and side/rear elevations blank.

Regression/detail check: No regression vs stage 3: same offset bbox, sparser sides correct; unfixable merged footprint caps fit at 2.5, below pass bar. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
