---
nrhp_ref: '84000754'
name: San Carlos Hotel
state: arizona
county: yuma
city: Yuma
address: 106 1st St.
gers_id: 5ea93443-21bd-4519-a667-3b84369b506d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.61770986
lat: 32.72560984
eave_height_m: 13.4
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000754
sculpt: sculpt.py
anchor:
  lon: -114.61770986
  lat: 32.72560984
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000547d9d8a8aa75cc0af772403e55c404023916c648da75cc02c0fd253e45c4040c4e7f3f68ca75cc05ae0e12cdb5c4040dedf450488a75cc00d9fbeafdb5c40409719db1088a75cc07d68d59ddd5c40405b8efc6687a75cc02f9d7bb4dd5c4040912e916687a75cc07c4e3052de5c4040c7ce256687a75cc01dfe3ff3de5c404026f103a186a75cc011f46107df5c4040e64cc92885a75cc03aa1212ddf5c40401b77949485a75cc02b65be28e65c4040d84d846888a75cc0ba394b7fe55c4040a8b2de5e88a75cc079083e61e45c404072c45a7c8aa75cc0d38151eee35c4040547d9d8a8aa75cc0af772403e55c4040
  bbox:
  - -114.6180049
  - 32.7254387
  - -114.6175024
  - 32.7257739
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000754 — San Carlos Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

Four-story reinforced-concrete hotel, irregular plan 90x100ft, flat roof concealed by undulating geometric band and central parapet with decorative geometric forms, flat-headed windows in horizontally banded recessed bays, three pilasters rising from above ground-floor entry to parapet, tapered light shafts with geometric floral motifs terminated by finials, central spandrels with geometric forms, awning over brick street front. Photo: five levels incl. ground, central pilaster bay, finials. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `5ea93443-21bd-4519-a667-3b84369b506d` v2, score 0.0, dist 358.4 m,
area 1272.1 m², height 11.918181419372559, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Hotel San Carlos Apartments.
identity_held: no candidate within 390m of NRHP point; reassigned to 5ea93443 named Hotel San Carlos Apartments (1272m2, h11.9) by exact name convergence, NRHP point ~465m from footprint; footprint merged/larger than 90x100ft, modelled main block within it.
Anchor = footprint ring vertex-mean (-114.61770986, 32.72560984), never the NRHP point [-114.62266590399997, 32.72597378000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.5×34.1 m frame (u at 184.5°, front S at +v);
   modelled main mass u -15.3..16.6, v -14.7..15.3 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Modelled width cut to documented 90 ft front (27.43 m) within merged footprint; side elevations given regular window bands. Name-convergence identity / merged footprint remains held.

Heights eave 13.4 m / total 14.6 m from nomination dimensions, story count and
photo proportion. Palette wall [0.84, 0.79, 0.7, 1], roof [0.55, 0.5, 0.45, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 84000754 San Carlos Hotel

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Footprint is merged/larger (1272 m2) than documented 90x100 ft plan and NRHP point is ~465 m away; identity rests on exact name convergence
footprintProblem: merged

## Critique
Four-story (five-level) flat-roof block with banded recessed-bay windows, three pilasters to parapet, cone finials, central geometric parapet, undulating band (simplified) and street awning matches photo elements. Side elevations sparse; geometric/floral motifs token only.

## Regression / detail check
Window banding regular across levels; finials are correct silhouette detail, not statues/spires. Footprint fit fails pass bar.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: identity rests on exact-name convergence with NRHP point ~465 m away and merged 1272 m2 footprint
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Width cut to documented 90 ft front and side elevations given regular window bands; four-story flat-roof block, pilasters, cone finials, central parapet, undulating band and awning present, motifs token.

Regression/detail check: Vs stage-3: width/side-band corrections; finials are finials not spires, windows regular, no signage lettering.
