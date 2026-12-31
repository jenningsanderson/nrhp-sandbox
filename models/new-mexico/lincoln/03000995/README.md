---
nrhp_ref: 03000995
name: Carrizozo Woman's Club
state: new-mexico
county: lincoln
city: Carrizozo
address: 908 Eleventh St.
gers_id: 0655b5b0-1a8c-408a-8059-fbba1907ce18
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.87881042
lat: 33.64272387
eave_height_m: 4.2
total_height_m: 6.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000995.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000995.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000995
sculpt: sculpt.py
anchor:
  lon: -105.87881042
  lat: 33.64272387
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000007cddd8a23b785ac0319a95ed43d2404076c1e09a3b785ac02f6013e346d2404023eefb813c785ac06b1ca0ea46d240404c6da9833c785ac0dca96f4f46d2404045a79d503e785ac0be62b25d46d240402849d74c3e785ac040b15fc147d240406375f5743f785ac0a6ec99ca47d240403f12407b3f785ac03ccc4d8a45d2404062ff2be13f785ac02a615c6045d2404033d7b33140785ac06060b1e144d240401bc3f75940785ac08422275d44d24040c7c49c5640785ac04f852e9743d240400941fd1d40785ac04395f5f642d24040eb6f09c03f785ac0fc44549742d240409eec66463f785ac09c0e098442d240403f5af7ea3e785ac0bab1eabd42d240405d5c99a63e785ac04ffbf72a43d240404c56a0713c785ac0ae03311a43d240408e171c6f3c785ac042d774f343d240407cddd8a23b785ac0319a95ed43d24040
  bbox:
  - -105.8789277
  - 33.6426549
  - -105.878638
  - 33.6428159
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000995 — Carrizozo Woman's Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1939 one-story Pueblo Revival, flat roof, curvilinear stepped parapet with 1939/Zia medallion, beige stucco over adobe, exposed vigas front and spoke-like around circular Round Room at SW corner, 40x8ft portal with round posts/corbels center front, carved double doors flanked by grouped 6/6 windows, stone patio/kiva fireplace and buttressed stone chimney at rear. Photos 1-2 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `0655b5b0-1a8c-408a-8059-fbba1907ce18` v2, score 37.0, dist 22.8 m,
area 309.1 m², name "Historic Carrizozo Women's Club", evidence ['dist 22.8m', "name-sim 0.79 'Historic Carrizozo Women's Club'"].
Named candidate 'Historic Carrizozo Women's Club' score37 dist22.8 chosen over nearer (19.2m) unnamed house; footprint's round SW lobe matches documented Round Room, confirming identity.
Anchor = footprint ring vertex-mean (-105.87881042, 33.64272387), never the NRHP point
(-105.87914382599996, 33.64261864200006).
Footprint problem: merged/irregular plan incl. portal/patio edges; prism walls follow footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.66×19.45 m plan on footprint axes
   (u at 13.9°, front at -v), flat roof, eave 4.2 m / total 5.0 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: portal with round posts, viga ends, parapet band, Zia medallion disc, stone chimney.

Heights: Eave 4.2/total 5.0m parapet from one-story form + photo proportion; Overture height 4.15m consistent. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Fan-triangulated pitched roof + floating outline deleted: flat parapeted main mass + circular Round Room (cylinder, spoke vigas, grouped windows); stepped front parapet with Zia disc medallion, front viga row, 40ft portal on round posts/corbels, carved double doors flanked by grouped 6/6 windows, stone chimney/patio.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Zia medallion enlarged to 1.7m with ray bars; front and Round Room spoke vigas enlarged/protruding; grouped 6/6 windows widened as box openings; portal posts/corbels/beam strengthened against the merged portal/patio footprint; beige stucco trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
