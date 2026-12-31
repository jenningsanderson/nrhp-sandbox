---
nrhp_ref: '80000767'
name: Tempe Hardware Building
state: arizona
county: maricopa
city: Tempe
address: 520 S. Mill Ave.
gers_id: b5ab4646-b1e2-442c-824d-49932901e103
overture_version: 1
status: held
held_reason: identity_held merged footprint
lon: -111.93962182
lat: 33.42579508
eave_height_m: 13.7
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000767.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000767.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000767
sculpt: sculpt.py
anchor:
  lon: -111.93962182
  lat: 33.42579508
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000b76dce7726fc5bc07412a5187bb64040d2263dc21ffc5bc0a3c453347bb640408b60d2ce1ffc5bc034a891f183b64040f583ba4821fc5bc0ab20ab0084b6404087e9318026fc5bc093dedc0484b64040b76dce7726fc5bc07412a5187bb64040
  bbox:
  - -111.9398499
  - 33.4256316
  - -111.9394384
  - 33.4259039
publishable: false
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held merged footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000767 — Tempe Hardware Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: 1898 three-story brick, 50ft front x 95ft sides, 45ft facade east on Mill, 3 bays, central semicircular stone arch entry, paired arched windows centre, triplicate flat-arch 2nd / round-arch 3rd windows in flanking bays, denticulated parapet, storefronts + canopy. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `b5ab4646-b1e2-442c-824d-49932901e103` v1, score 90.0, dist 0.0 m,
area 1134.7 m², sources OpenStreetMap, USGS Lidar. score90 point-in but footprint 1135m2 merged vs documented 441m2; merged-shrink 15.2x29m at east frontage, identity_held.
Anchor = footprint ring vertex-mean (-111.93962182, 33.42579508), never the NRHP
point (-111.93962173399996, 33.42580723900005). Held/identity flags: identity_held merged footprint; documented-dims shrink flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 13.7 m / total 14.6 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): triplicate flanking windows beside paired centre windows, parapet dentils, sparser secondary elevations. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 80000767 Tempe Hardware Building

Scores: 4.0/3.0/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: flanking bays have paired windows, not documented triplicate flat-arch 2nd / round-arch 3rd windows
footprintProblem: merged

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 3-storey brick 50ft front x 95ft sides, 45ft east facade 3 bays, semicircular stone arch entry, paired centre windows, triplicate flanking windows, dentil parapet, storefronts/canopy. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: tall documented block and parapet correct.
- Openings: centre paired arches and storefronts good; flanking count wrong, dense invented windows on side/rear elevations.
- Features: canopy slab, bands, arch entry present; stone arch/dentils simplified to trim.
- Materials: brick TEXTURE correct; flat roof grey.
- Footprint: merged 1135m2 shrunk to documented 441m2 at east frontage, capped 3.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 4.0/3.5/3.5/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: merged footprint shrink to documented 50x95ft block; storefront/canopy simplified
footprintProblem: merged

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Triplicate flanking windows beside paired centre windows now read on front, flat-arch 2nd/round-arch 3rd distinction coded, parapet dentils added, secondary elevations sparser. 3-storey brick massing and semicircular entry present; brick palette correct.

Regression/detail check: No regression vs stage 3: same bbox, denser front rhythm is documented, party/secondary simplification is a correction; merged cap holds footprint at 3. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
