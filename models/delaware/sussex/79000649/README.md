---
nrhp_ref: '79000649'
name: St. Paul's Episcopal Church
state: delaware
county: sussex
city: Georgetown
address: E. Pine St
gers_id: c352b033-5d58-426f-a986-061609760fe9
overture_version: 2
status: held
lon: -75.38253207307693
lat: 38.690521838461535
eave_height_m: 5.2
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000649.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000649.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000649
anchor:
  lon: -75.38253207307693
  lat: 38.690521838461535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000b9814c7c7fd852c0d0e2d6ee685843409b20ea3e80d852c08f83b7ac675843405fc31db97fd852c084656ce8665843406552431b80d852c04ff685466658434061ccf1657dd852c098b4f34762584340799e2e417cd852c00e83f92b645843401a8288797bd852c0fdd5880563584340d28a6f287cd852c069a620e4615843405c8bbbe67ad852c08192020b60584340385618117bd852c0407562c55f5843406e5809cc79d852c0dce33be75d584340bcf5509179d852c04db38a485e58434016b71b8e78d852c059f1b2cb5c58434010ccd1e377d852c0472465e65d58434034d3629577d852c0a19d78735d58434016026f3777d852c0598f56105e584340d4de967e78d852c0e79f2af05f5843401c63827577d852c0218491a861584340b0027cb779d852c0555dd1f7645843409e21c1f979d852c09794168964584340e5b67d8f7ad852c0eaa6de646558434080ee70e07ad852c04f2ad0dd645843404fda65097cd852c0a2500592665843404948a46d7cd852c08423edeb65584340a719f78b7ed852c06bd5ae0969584340bffc04067fd852c0e2395b4068584340b9814c7c7fd852c0d0e2d6ee68584340
  bbox:
  - -75.3828275
  - 38.6903319
  - -75.3822764
  - 38.6907055
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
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
  sculptor_agent: 32aa2aba-c63d-415a-9137-d496c17638be
  judge_agent: e4836605-7cbb-4236-a319-bc27f228e2e3
  fix_agent: 9bf97223-de78-4d27-98a3-3b3978bd5db3
  rejudge_agent: 246af7cb-60d0-4056-816f-718d7146d3fc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000649 — St. Paul's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7: 'three-bay rectangular brick structure with a gable roof and flared eaves. A tall Gothic steeple with spire with pent eaves and cross gables rises from the center bay at the front... supported at the front corners with stepped buttresses'; 'Inflected arch lancet windows with quatrefoil tracery... in left and right front bays. Three such windows extend along each side wall'; 'Small lean-to wings flare out from the apse'; 'massive stained-glass rose window over the altar'; 'modern vestibule at the front... arched portals'. Photos 1 front, 2-4 side/rear+addition, 5 spire detail, 6 apse/rose.

Match decision: Top candidate chosen: GERS c352b033-5d58-426f-a986-061609760fe9 v2, score 55.8, dist 9.2 m, area 699.8 m2, exact name 'St. Paul's Episcopal Church', Overture height 4.83 m. Footprint merges church (NW) with 1940s addition + modern church hall (SE lobe); only the church is modelled, SE lobe left unbuilt. Footprint problem: merged complex, anchor unverified.
Identity confidence: confident — exact name, church plan (tower/nave/apse) reads in NW portion of footprint.
NRHP point [-75.38242648399995, 38.69066574800007] (never the anchor). Anchor = footprint ring
vertex-mean (-75.38253207307693, 38.690521838461535), unverified. No Mapillary used;
NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, and documented
   features (see sculpt.py); lettering/signage not modelled.

Heights: eave 5.2 m, total 19.0 m. Nave eave 5.2/ridge 9.2 m, tower to belfry 11.0 m, spire to 18.6 m + cross 19.0 m, from Photo 1 proportions vs ~12 m nave width. Overture height 4.83 m approx eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Render checked against nomination
photos; obvious errors fixed before stage-3.

## Stage 5 fix (judge HELD 2.9)
Largest discrepancy addressed: spire narrowed from 5.3 m-wide pyramid to inset
3.2 m-wide slender spire (12.3-18.6 m) over an inset belfry stage with paired
lancets front and both sides, pent-eave/cornice bands, and cross-gablets on all
four faces at the spire base (Sec.7 cross gables, Photos 1/5); paired tower
lancets replace the single opening. Rose window enlarged to a 2.9 m disc centred
in the rear apse gable with a tall lancet below (Photo 6). Regression check:
window counts/regularity unchanged elsewhere, no added complexity beyond
documented cross-gables/belfry. Render checked: slender spire + cross-gable
silhouette read correctly; the PNG painter renderer clips the rose disc's lower
half behind the apse wall (geometry is a full disc proud of the gable).
Saved rounds/stage-5.gltf = candidate.gltf.

## Judge reviews

# Judge — 79000649 (separate critical judge, did not sculpt)

Final scores: 3.0/3.0/2.5/3.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Squat plain pyramid spire with no cross-gables/belfry tracery, and the massive rose window reduced to a tiny half-disc.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Rendered candidate.gltf with pipeline/render_gltf_png.py and compared with cached nomination Text/Photos.

Identity: confident — exact Overture name and tower/nave/apse plan in NW lobe; SE addition/hall lobe of merged footprint left unbuilt, so footprint fit is penalised. Massing has nave, apse with lean-to wings, centre-front tower and vestibule, but spire (5.3 m wide pyramid) reads far squatter than the tall slender Gothic spire in Photos 1/5 and lacks cross-gables and elaborate belfry bracing; stepped buttresses and pent-eave band only partly compensate. Openings counts are right (front flanking lancets, three per side) and regular, but belfry is a single opening and rose window is undersized/mis-scaled. Brick texture/dark roof palette correct (render ignores wall texture). Regression/detail: silhouette detail (cross-gables, tracery) missing rather than simplified.

## Re-judge stage-5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged footprint's SE addition/hall lobe remains unbuilt, and cross-gablets read as chunky roof blocks without belfry tracery.
footprintProblem: merged
Justification: Stage-5 fix verified in fresh render (candidate=stage-5): spire now tall/slender inset pyramid over inset belfry with paired lancets front/sides, pent-eave/cornice bands and cross-gablets on four faces per Photos 1/5 and Sec.7; rose enlarged to 2.9 m disc in rear gable (painter renderer clips lower half, geometry full disc in sculpt.py) with tall lancet below. No regression in nave/apse/lean-to wings, three lancets per side, buttresses or brick palette. Remaining: tracery/quatrefoil absent, gablets coarse, SE merged lobe unbuilt so footprint 2.5 bars PASS despite improvement from 2.9.
Identity: confident — exact Overture name, tower/nave/apse plan in NW lobe of merged footprint.
