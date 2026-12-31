---
nrhp_ref: '83001630'
name: Laboratory of Anthropology
state: new-mexico
county: santa_fe
city: Santa Fe
address: 708 Camino Lejo
gers_id: c732883d-0257-4652-a68f-811dbd3787cb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.92512405
lat: 35.66413354
eave_height_m: 5.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001630.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001630.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001630
sculpt: sculpt.py
anchor:
  lon: -105.92512405
  lat: 35.66413354
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000220000004ae2f615357b5ac0a9b23918fbd44140cd4a49c5357b5ac0a4c7ef6dfad44140f7e39b12357b5ac02df9e989f8d44140b581e096347b5ac0e6bcb502f9d44140cdaca580347b5ac00adb4fc6f8d44140217dee5f347b5ac08d8b59e5f8d441402121ca17347b5ac0162de521f8d441407bf99d26337b5ac0e0b7c60cf9d4414098b38872337b5ac0e5d022dbf9d4414015037f53337b5ac0d3c155f9f9d44140b6fa4564337b5ac0392ba226fad441400ab48531337b5ac086522058fad4414009217b18357b5ac0b37c5d86ffd441400f6e217e347b5ac030b2ae1b00d541404f99f628377b5ac020d26f5f07d541400edeb29e357b5ac03d13f5dd08d54140f123c852357b5ac037fa980f08d541406f7c92e0327b5ac0b98ac56f0ad541407be29414337b5ac0fa038afd0ad541402eecc440327b5ac0001de6cb0bd54140e17f2bd9317b5ac0a7a90ab20ad54140f93a5fa2307b5ac089d2dee00bd541405d9e735c327b5ac0ecfb709010d5414008605edb367b5ac02f2bb92f0cd5414001101c3c387b5ac06616a1d80ad54140075a2668387b5ac0891a96500bd5414012a3e7163a7b5ac0d7eb27ad09d54140307777ae397b5ac055f99e9108d541409b13c5f5397b5ac014dcfe4b08d541400127254e387b5ac0e6971cd203d54140847b0a25387b5ac0ce8360fa03d541400e7ff21c367b5ac06641727cfed44140ea494f47367b5ac0e9955753fed441404ae2f615357b5ac0a9b23918fbd44140
  bbox:
  - -105.9254205
  - 35.6638224
  - -105.9248434
  - 35.664568
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001630 — Laboratory of Anthropology

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1930-31 John Gaw Meem Laboratory of Anthropology, Spanish-Pueblo Revival; central entrance lobby, three galleries + tall two-story lounge/library wing with sculptural buttresses and apse-like rear buttress, L-shaped office wing subdivided in three parts with differing parapet heights/fenestration/projecting vigas, portal before galleries, irregular small office windows, adobe masses. Photos: long stepped adobe elevations, portal columns, buttressed lounge wing.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `c732883d-0257-4652-a68f-811dbd3787cb` v2, score 105.1, dist 0.0 m,
area 1321.8 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Museum of Indian Arts and Culture Laboratory of Anthropology'.
named (Museum of Indian Arts and Culture Laboratory of Anthropology) score 105 point-in, 1322m2; outline is a bent/L complex (fill 0.36 of bbox), modelled as lounge/gallery/office wings following outline arms, not bbox slab.
Anchor = footprint ring vertex-mean (-105.92512405, 35.66413354), never the NRHP point
(-105.92510146599994, 35.66442540400004).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at 30.8°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 5.6 m / total 7.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Two plain buttress boxes replaced by four three-tier sculptural buttresses plus cylindrical apse buttress; gallery portal columns/corbels/beam enlarged; stepped parapet bands per wing; irregular office fenestration; projecting vigas.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Regular fenestration and viga rows added to gallery/lounge/office wings, tall lounge windows between buttresses, entrance door, flat caps panelized, wall baseColorFactor. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 83001630 Laboratory of Anthropology (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`83001630-render.png`, 4 azimuths; combined sheet `83001630-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2/3/3.5 = 2.60
Verdict: HELD
Largest discrepancy: buttressed two-story lounge/library wing and portal-before-galleries are not distinguishable in the stepped flat blocks
footprintProblem: bent-complex

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Bent plan and stepped parapets follow footprint, but sculptural buttresses/apse, irregular office fenestration, vigas and gallery portal columns are largely absent.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: bent-complex) -->
footprintProblem: merged

## Re-judge (stage 5)
Tiered buttresses and cylindrical apse now distinguish lounge/library wing (az0/90) and gallery portal reads (az270); bent stepped plan follows footprint, but roofs are pyramidal slabs and fenestration almost absent.
Re-judge scores: 3/2/3/3/3.5 = 2.90
Verdict: HELD
Largest discrepancy: buttressed wing improved but openings/vigas largely absent on blank stepped blocks
footprintProblem: merged

## Re-judge (stage 6)
Bent stepped plan, tiered buttresses, cylindrical apse, gallery portal (az270) and new fenestration/viga rows read; several wing elevations (az90) remain near-blank and windows tiny. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: fenestration still absent/tiny on several wing elevations
footprintProblem: merged
