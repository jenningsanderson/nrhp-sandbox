---
nrhp_ref: '80001099'
name: Jefferson County Courthouse
state: georgia
county: jefferson
city: Louisville
address: Courthouse Sq.
gers_id: 686dc516-a73a-4900-8f23-c31f014a0721
overture_version: 2
status: finished
held_reason: null
lon: -82.40847009
lat: 32.99822114
eave_height_m: 9.0
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001099
sculpt: sculpt.py
anchor:
  lon: -82.40847009
  lat: 32.99822114
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000270000008291f2ee239a54c0e7d88bb2c87f404023fce659249a54c040c23060c97f4040a034d428249a54c08d17c1b5c97f40409a5a5b1d259a54c08c118942cb7f4040bdeb223b259a54c0aa2a3410cb7f40401c7e9296259a54c0276085a5cb7f40404c474ac4259a54c08007ab56cb7f40401603da0c269a54c00f4cc9cdcb7f4040924c987a279a54c06f46cd57c97f404045f70725279a54c0584cb6cbc87f4040dae4f049279a54c0286cf58bc87f40406327bc04279a54c017a5df19c87f40409f286442279a54c0d5592db0c77f4040529154f0259a54c05f2f0384c57f40403ad9bc60269a54c03ccfe9c3c47f4040d410b0b1269a54c0180d7448c57f404039019711289a54c03d79fdeec27f40408143030c269a54c08c22b59abf7f4040a00326cb249a54c0c79052bfc17f404029154328259a54c02b84d558c27f4040e151746e249a54c08425c396c37f4040b243a10a249a54c0907758f2c27f4040dc1e7354249a54c031b7d672c27f4040b8793e5e239a54c0f70082dec07f40400012972d239a54c085178e31c17f4040c410efef229a54c0c149e4ccc07f4040cbd0c2af229a54c07f129f3bc17f404000153367229a54c0f1cd80c4c07f4040ef50b92e219a54c031410ddfc27f4040a7cf6971219a54c031cb434bc37f40403c4a253c219a54c0251d8aa7c37f4040fbe4cd86219a54c072a02c21c47f4040dd2ae33a219a54c0b91ee0a4c47f4040487f7912229a54c0beef8403c67f4040b9f2a32b229a54c08305e6d7c57f4040dcf698a3229a54c0fa635a9bc67f40407143424a229a54c088d68a36c77f40404d7e3095239a54c00a0b934ec97f40408291f2ee239a54c0e7d88bb2c87f4040
  bbox:
  - -82.4086956
  - 32.9980348
  - -82.4082753
  - 32.9984071
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001099 — Jefferson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no file).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge: 4/3/4/3/5 = 3.80 PASS.

## Evidence

Neoclassical cream brick/stone courthouse, cross plan, projecting Ionic tetrastyle entrance with pediment and bullseye window, plain entablature, brick quoins on corner pavilions, central clock tower with hooded clocks, ribbed dome and finial; second-floor courtroom. Photos PDF is a 1-page not-digitized placeholder (identical hash to other placeholders); text-only, no Mapillary panoramas within 300 m.

## Match decision

Chosen GERS `686dc516-a73a-4900-8f23-c31f014a0721` v2, score 130.0, dist 0.0 m,
area 876.8 m², sources OpenStreetMap, Microsoft ML Buildings. score 130.0 point-in-footprint, name-sim 1.00 'Jefferson County Courthouse', dist 0.0 m, area 876.8 m2, margin 122.3 over next candidate. Cross-plan footprint (u -21.5..12.0, v -19.7..21.3 at 45 deg) with NE entrance projection matches the nomination cross plan. Identity confidence: high.
Anchor = footprint ring vertex-mean (-82.40847009, 32.99822114), never the NRHP point
(-82.40848332199994, 32.99819497500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 45°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs/statue
   as documented; lettering not modelled.

4. Judge gate (stage-4, no geometry change): 4/3/4/3/5 = 3.80 PASS. Largest discrepancy: tall round-arched windows + near-black quoins unsupported (text-only).
5. Fix (stage-5, = candidate): rectangular keystoned windows (trim keystones on NW/SE/SW upper windows), quoins slimmed and cream-brick wall-toned; no other geometry changed. Regression check vs stage-3: no complexity added beyond the judge's largest discrepancy/evidence; window regularity/silhouette preserved.

Heights eave 9.0 m / total 21.0 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.82, 0.76, 0.64, 1], ROOF [0.42, 0.44, 0.46, 1],
ACCENT [0.25, 0.27, 0.3, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama search returned no panoramas near this site and was not used — NPS
text/photos were the evidence (text-only where Photos PDF is a not-digitized
placeholder, noted above).

## Judge reviews

# Judge review — georgia/jefferson/80001099

Independent judge (Georgia j-ga13/14, separate from sculptor, LOCAL ONLY).
Method: read nomination Section 7/description and photos from cache-ga13 (text-only where Photos PDF is a not-digitized placeholder, noted below), viewed candidate render vs evidence, checked README match decision. Wall texture renders beige/pale in the PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Scores: 4/3/4/3/5 = 3.80
Verdict: PASS
Largest discrepancy: tall round-arched windows and near-black quoin blocks are unsupported by the text-only survey form, which documents keystoned courtroom windows and brick quoins on a cream brick/stone facade
footprintProblem: none

Text-only evidence (Photos PDF not-digitized placeholder, no Mapillary within 300 m per README), judged against the thematic courthouse survey text. Cross plan, projecting Ionic tetrastyle entrance with pediment and bullseye, plain entablature band, corner-pavilion quoins, central clock tower with hooded clock discs, faceted ribbed dome and finial all read in render/code. Bay counts are inferred (flagged) but regular on all arms; arch shape is invention beyond the text. Cream brick palette correct; roof grey and dark accent are inferred. Footprint score 130, point-in-footprint, exact name, cross outline with NE entrance projection matches the documented cross plan.
Regression/detail check: windows regular and aligned per floor, no irregular overlap; dome+finial silhouette is a dome, not a spire/statue, no chimneys/signage invented. Fix-round note: rectangular keystoned windows and brick-toned quoins would raise openings/materials.

## Re-judge (rj-ga13/14, separate agent, LOCAL ONLY)
Method: re-read cache-ga13 nomination text (text-only, Photos PDF not-digitized placeholder), rendered candidate.gltf (= stage-5, hash differs from stage-3) and compared vs evidence/README match. No sculpt.py edits.
Final scores: 4/4/4/3/5 = 4.00
Verdict: PASS
Largest discrepancy: bay counts and roof/accent colours remain inferred from the cross-plan footprint and text-only survey form, with no photo evidence to confirm them
footprintProblem: none

Stage-5 fix verified: windows are now rectangular with keystones (no unsupported round arches) and quoins are slimmed, cream-brick wall-toned blocks, matching the documented keystoned courtroom windows and brick quoins. Cross plan, Ionic tetrastyle entrance/pediment/bullseye, entablature band, clock tower, ribbed dome and finial unchanged and correct in kind. Materials stay 3: cream palette is documented but grey roof/dark accents are inferred and wall texture renders beige in the PNG renderer. Footprint score 130, point-in-footprint, exact name, cross outline with entrance projection.
Regression/detail check: windows regular/aligned per floor, no new complexity; dome+finial silhouette is a dome, not a spire/statue; no chimneys/signage invented.
