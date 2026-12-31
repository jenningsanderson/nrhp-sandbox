---
nrhp_ref: '97000369'
name: Alpine Elementary School
state: arizona
county: apache
city: Alpine
address: 11 and 12 Co. Rd. 2052, near jct. with US 180
gers_id: c81cf08b-134b-4079-9556-a991877459d3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.14173564
lat: 33.84746776
eave_height_m: 3.7
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000369
sculpt: sculpt.py
anchor:
  lon: -109.14173564
  lat: 33.84746776
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000b641374511495bc025276e707dec4040843b61d314495bc0a27664517dec404066dd9acf14495bc07f8c14257cec40407e1f69cb14495bc0a33a1dc87aec4040a3b6685c13495bc05c74b2d47aec4040f098cb5713495bc08c2c996379ec40406db477a114495bc069b2da5779ec4040d2d8a89814495bc05e10919a76ec4040e6b1666410495bc0f3fd79bf76ec40403394c95f10495bc07ce7bc6b75ec40402e39ee940e495bc0881fad7b75ec40402e50f7a60e495bc0eb8abe277bec404080457efd10495bc0f7949c137bec404062e7b7f910495bc0f7240bf379ec40408b04094012495bc0686a23e879ec40404a438d4212495bc0c786c9af7aec40401b66683c11495bc02cc203b97aec4040b641374511495bc025276e707dec4040
  bbox:
  - -109.1418961
  - 33.8473334
  - -109.141515
  - 33.8475781
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000369 — Alpine Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

Alpine Elementary School: 1930 two-room one-story side-gabled red-limestone schoolhouse, uncoursed ashlar with white limestone quoins, galvanized corrugated metal roof, east main entry vestibule with stone piers/concrete arch/keystone and entry gablet, similar west rear arch, double doors, 2/2 and 4/4 double-hung windows, knee-braces/decorative shingles at gables; plus contributing 1938-39 white-limestone LDS ward chapel, 1.5-story cross-gabled, composition shingle, recessed porch, arched casements (modelled as secondary east block, simplified). Photo 1 (schoolhouse) viewed.

## Match decision

Chosen GERS `c81cf08b-134b-4079-9556-a991877459d3` v2, score 90.0, dist 0.0 m,
area 646.9 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0 m, area 646.9 m2, margin 74.1; footprint merges schoolhouse + chapel + modules, two contributing masses modelled within it, internal division approximate. Identity high, complex footprint.
Anchor = footprint ring vertex-mean (-109.14173564, 33.84746776), never the NRHP point
(-109.14159294399997, 33.84748112700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.0×11.0 m block on footprint axes (u at 0°,
   centre offset -3.5,5.0 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 2.80): chapel scaled down within the SE footprint block (10x12 m to 8x9 m main block, ridge 7.4 to 6.9 m) with dark composition-shingle roof (darker than school metal roof); schoolhouse shifted to align with NW footprint block; red limestone reddened. Internal division of merged footprint still approximate. Awaiting re-judge.

Heights eave 3.7 m / total 6.1 m from nomination form, documented
dimensions and photo proportion. Wall [0.58, 0.36, 0.3, 1], roof [0.62, 0.63, 0.64, 1], accent [0.85, 0.82, 0.76, 1],
texture ashlar. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 97000369 Alpine Elementary School

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Complex merged footprint: chapel scale/placement relative to the schoolhouse is approximate and the chapel reads oversize and detached
footprintProblem: complex

Side-gabled schoolhouse with arched east entry vestibule, white quoins, corrugated metal roof and regular double-hung windows matches photo/text, and the white cross-gabled chapel with arched casements is included as a secondary mass. Red limestone reads tan, chapel composition-shingle roof should be darker than the school's metal roof, and internal division of the 647 m2 merged footprint is unverified.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.

## Re-judge — stage-5 (independent)

Independent re-judge (did not sculpt/fix this model). Compared stage-5/candidate render vs stage-3 render, README stage-5 note, and cache-az1-0 nomination text/photos. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Complex merged footprint internal division remains approximate: chapel still reads detached/simplified beside schoolhouse, entry arch/vestibule and recessed porch weak
footprintProblem: complex

Stage-5 scales chapel down (8x9 m, ridge 6.9 m) with dark composition-shingle roof distinct from school galvanized metal roof, aligns schoolhouse to NW block, and reddens limestone with ashlar texture. Regression/detail: no new complexity, gable/chimney silhouette plausible, arched casements/quoins/knee-braces simplified; footprint merging school+chapel+modules caps fit.
