---
nrhp_ref: '70000417'
name: San Estevan del Rey Mission Church
state: new-mexico
county: valencia
city: Acoma
address: On NM 23
gers_id: 4d61e6ea-12c5-4ee7-bfb4-79e308a15fe9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.58247923
lat: 34.89533429
eave_height_m: 10.7
total_height_m: 15.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000417
sculpt: sculpt.py
anchor:
  lon: -107.58247923
  lat: 34.89533429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000092d15c024be55ac06951442b9c724140097888354be55ac092d0f12c9c724140fc5069c44ce55ac0d47d00529b724140fc6772d64ce55ac0f973c06499724140cea4f21b4be55ac07d86263f987241409bbae12d46e55ac012ead8f7977241405f155e3846e55ac0e8cc87b1967241402aa913d044e55ac0245b029596724140cb89d1ce44e55ac0e86a2bf6977241409b3347fb44e55ac065e833fb977241406665a0d744e55ac0270692c19b72414036b3f1bb44e55ac0ce0248c89b724140849554b744e55ac0aa262d019d7241402a1c412a45e55ac06865b1039d724140b3ce9d0546e55ac07aa290099d724140b3ce9d0546e55ac0b6ee8bf09b72414092d15c024be55ac06951442b9c724140
  bbox:
  - -107.5828148
  - 34.8952204
  - -107.5823191
  - 34.8954174
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000417 — San Estevan del Rey Mission Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1629-42 adobe mission church 150x40ft facing east, battered walls over 35ft high (7ft/5ft thick tapering), flat adobe roof with parapet several feet high, canales, projecting vigas on corbels, bare east facade with entrance door + choir window only, square flanking towers rising to belfries with rectilinear openings, coffin plan narrowing to polygonal west sanctuary, few high south windows, one-story convento north. Photos viewed (east front/towers, north/west).
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `4d61e6ea-12c5-4ee7-bfb4-79e308a15fe9` v1, score 145.0, dist 0.0 m,
area 624.1 m², name 'San Estévan del Rey Mission Church', evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint', "name-sim 1.00 'San Estévan del Rey Mission Church'"].
Score145 point-in + name-sim 1.00 'San Estevan del Rey Mission Church'; footprint 45.1x21.7m close to documented 45.7x12.2m plus towers/convento edge.
Anchor = footprint ring vertex-mean (-107.58247923, 34.89533429), never the NRHP point
(-107.58254791499996, 34.895304209000074).
Footprint problem: width includes towers/convento edge; prism follows outline.

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.08×21.67 m plan on footprint axes
   (u at -2.4°, front at +u), flat roof, eave 10.7 m / total 15.5 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: flanking towers + belfries, parapet, vigas, cross.

Heights: Wall eave 10.7m (35ft documented), towers total 15.5m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Sunken fan roof + floating truss outline deleted: battered stacked nave with flat parapet roof, coffin-plan narrowing to polygonal west sanctuary, twin battered towers with arched belfries/parapets/crosses, bare east door+choir window, canales/vigas, high south windows, low convento range with portal.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Twin towers raised to 15.0m with 1.55m arched belfries, string courses and larger crosses against the 35ft nave walls; high south windows moved onto the upper wall plane (v=-6.0, removing the floating slit) as box openings; canales/vigas enlarged; convento demoted; adobe trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
