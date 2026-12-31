---
nrhp_ref: 72000417
name: Moana Hotel
state: hawaii
county: Honolulu
city: Honolulu
address: "2365 Kalakaua Ave."
gers_id: 5930b20d-cf76-48f0-93a0-2761e642074c
status: held
held_reason: "balcony legibility; diagonal edges approximated"
footprint_problem: none
lon: -157.82679278999998
lat: 21.276567829999998
eave_height_m: 16.0
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000417
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3, features: 3.5, materials_color: 3, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: "balcony legibility; diagonal edges approximated"
  review_status: "independent re-judge after stage-5 fix (rejudge-2.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.82679278999998
  lat: 21.276567829999998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture candidate tranche-3 (version 3)
  footprint_wkb_hex: 010300000001000000290000000113b87577ba63c074f85a86ee4635406daef5a07bba63c032ee618acd46354085aba8667bba63c038dfe3a7cc463540d9c3a8b57aba63c0825bd2acc746354054083fcc79ba63c006fea666c5463540592437d479ba63c0773d87e8c64635401ef57c7279ba63c0f857eab4c94635408111ead877ba63c05d797f72ca4635401619784977ba63c03d68d196ce463540c06be1c376ba63c0bcdddca9ca4635403815a93076ba63c037bf06e9ce463540ffc5d8ae75ba63c0efca89d1ce463540fc72c17475ba63c0f5f75278d0463540efd6e88b73ba63c0ea944737c2463540d1a634ac73ba63c04a19822dc04635400322c49573ba63c0877f2260be463540a0c03bf974ba63c033d472b1b3463540dc20a4b874ba63c0c93d5dddb14635409b7631cd74ba63c0a50b5641b146354068d02bf973ba63c0de08e643ab463540725f18fa71ba63c018601f9dba463540ccd82b8771ba63c0b7a79a0fbe4635409901785571ba63c0d4e81f8ebf463540883a62e370ba63c0f6b292fbc2463540e7b8646670ba63c0e8548db9c64635405e17d92971ba63c02013df3fcc4635408d81d0d571ba63c0dca6d315c74635405d6dc5fe72ba63c0f4af9b08d1463540a2e018b872ba63c0b2a03028d34635406ce45f7072ba63c0400d2950d54635404e55eb0e73ba63c0d86322a5d9463540c204245073ba63c09e51a9c8d74635407a9adda473ba63c0b785425fd546354018af1e9c74ba63c06674f684db4635402d2ba80374ba63c02eabb019e0463540d3f6afac74ba63c05b4bb7dbe44635400894a87275ba63c064c4aae6de463540441f871c76ba63c00ee2b9ade34635405396218e75ba63c083bef4f6e74635408b1068fa76ba63c019a1e936f24635400113b87577ba63c074f85a86ee463540
  bbox: [-157.8275914, 21.2760508, -157.8262207, 21.2771334]
publishable: false
---

# 72000417 - Moana Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 3,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Quality verdict
PENDING-JUDGE, status held pending independent judge.

## Evidence

Original four-story wood center structure (1901, O.G. Traphagen), colonial clapboard, elaborate lobby opening to lanais, Banyan Court and sea; five-story concrete additions (1918) changed rectangle to H-shaped plan enclosing Banyan Court on three sides. Photos viewed: aerial from sea showing H plan/pitched roofs/Banyan Court, beach elevation with arched balconies, Kalakaua Ave elevation with porte-cochere and arched balcony bays (B/W). Nomination Text and Photos PDFs digitized (cache-first fetch,
2026-12-30); description read and photo pages rendered/viewed as noted.

## Match decision

Score 90 point-in-footprint, candidate named Moana Hotel, area 5591.6 m2, height 20.6 m. Outline is H-plan complex (original center + 1918 wings); modelled as Kalakaua-side bar (u 18..33), NW ocean wing (v 36..61), SE ocean wing (v -51..-35) and lobby connector, approximating diagonal Banyan Court edges with orthogonal bars.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `massing`).
2. Openings/features: documented doors/windows/lanai/balcony features (`openings`).
3. Materials/refinement: bands, columns/piers, steps, palette (`materials`).

## Palette / heights

Eave 16.0 m, total 18.5 m. Wall [0.94, 0.92, 0.87, 1], roof [0.52, 0.54, 0.5, 1],
accent [0.18, 0.22, 0.24, 1], texture clapboard (evidence in sculpt.py/README).

## Gaps

Diagonal Banyan Court footprint edges orthogonalised. Balcony/window rhythm regularised from photos. Roof colour assumed grey from B/W; original wood vs concrete wings not differentiated in colour.

## Stage 5 fix round (pending re-judge)

Prior independent judge: mean 2.90, HELD; largest discrepancy was blank
slab elevations (arched-balcony/lanai facades and Banyan Court openness
not reading; uniform five-story bars erasing the four-story wood centre).
Stage 5 (`rounds/stage-5.gltf`, candidate) addresses that: the original
centre street bar between the wings is lowered to four stories (eave
13.0 m, hipped roof) against the five-story 1918 wings/ends (eave
16.0 m); projecting balcony stacks (slab, solid parapet, side cheeks,
top rail, arched opening behind) are added at regular bays on the
Kalakaua, beach-end and Banyan Court faces, floors 2-4; the lobby
lanai gets five ground arches, upper arches, an awning on columns and
a court rail; cornices follow the differentiated eaves. The former
free-standing roof pavilions (unevidenced, floating over the SE roof)
are removed and replaced with slope dormers seen in the aerial photo.
Regression pass: window/balcony bays are on a regular ~5.5-6 m rhythm,
top-floor arches regular, no added irregular detail; silhouette now
steps centre-vs-wings per text/photos. Diagonal Banyan Court footprint
edges remain orthogonalised in the rectangular bars (footprint itself
fits the H plan; suggested footprint problem: none). No final
verdict/score set here; pending independent re-judge.
