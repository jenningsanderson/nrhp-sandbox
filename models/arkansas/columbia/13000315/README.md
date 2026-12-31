---
nrhp_ref: '13000315'
name: President's House
state: arkansas
county: columbia
city: Magnolia
address: E. Farm Rd.
gers_id: f014f03b-c599-42f2-82c7-9d1f28388be8
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.23310272
lat: 33.29593439
eave_height_m: 3.6
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000315
sculpt: sculpt.py
anchor:
  lon: -93.23310272
  lat: 33.29593439
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000c73bd1bfee4e57c0e5be30f4e3a54040a875768df14e57c06e742909e4a540400795b88ef14e57c0d51d30b4dfa5404076f05d94ea4e57c0bd7f3d70dfa5404076d95482ea4e57c047c5a464dea540405fb12bd2e94e57c071164042dea54040599533cae94e57c0247f30f0dca54040d72f7d54e84e57c024511eccdca5404065d35b4de84e57c0bd231928dfa54040fad4b14ae94e57c07058bf3edfa5404029594e42e94e57c075fb5179e0a540404f3ba17ce64e57c0fe82386ae0a54040ccb8a981e64e57c0c2d4e0c7e2a540401dd9a6c2e94e57c06e0498e8e2a54040a072a7cfe94e57c0af35a506e4a54040f99dcb79eb4e57c00234000ae4a54040997e8978eb4e57c0d944c1e7e2a54040e612fd90ed4e57c0b0c513e6e2a540406995f48bed4e57c0322e6695e3a54040151e34bbee4e57c0d92a1c9ce3a54040c73bd1bfee4e57c0e5be30f4e3a54040
  bbox:
  - -93.2334935
  - 33.2958007
  - -93.2328178
  - 33.2960217
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000315 — President's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; embedded nomination photos viewed where present)

1958 Mid-Century Modern SAU President's House (Wittenberg, Delony & Davidson): long low modified-cross plan, brown brick + vertical wood board, flat built-up tar roof with projecting eaves, small high front/north windows, rear/south sliding glass doors to terrace, central front projection (former garage below, balcony/bathroom above), broad concrete entry steps. Section 7 + embedded photos viewed; Photos PDF is an invalid placeholder. Photos PDF in cache is an invalid placeholder for this tranche;
evidence is the Text PDF (Section 7 + embedded photo pages). Mapillary not used.

## Match decision

NRHP point is ~207m north of the building; nomination coordinates 33.295965,-93.233049 fall inside Overture 'Alumni Center' footprint f014f03b (the former President's House/Welcome Center, now Alumni/Foundation), area 854.8m2, dist 199.6m from the erroneous NRHP point. Identity by nomination coordinates + name/function convergence; identity_held for point error and long complex footprint.
Chosen GERS `f014f03b-c599-42f2-82c7-9d1f28388be8` v2, area 854.8 m².
Anchor = footprint ring vertex-mean (-93.23310272, 33.29593439), never the NRHP point
(-93.23322780799998, 33.29782517000007). Frame u at 0°, 62.9×24.4 m footprint bbox
(centre offset u-4.92/v-2.56 m from anchor, folded into frame transform).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows, porch/portico/dormers as documented.
3. Refinement: bands/cornices, chimneys, columns, steps, signage band
   (lettering not modelled) as documented.

Heights eave 3.6 m / total 4.2 m from storey count and photo
proportion. Palette wall [0.42, 0.28, 0.22, 1] roof [0.25, 0.24, 0.23, 1] accent [0.16, 0.2, 0.24, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 13000315 President's House

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: front/rear openings float 3-4 m off the inset walls (placed on footprint-bbox faces), so the small high north windows and south sliding doors do not sit on the building
footprintProblem: complex

Identity: identity_held: NRHP point ~207 m erroneous; nomination coordinates inside Overture 'Alumni Center' footprint f014f03b-c599-42f2-82c7-9d1f28388be8.

Critique: Long low flat-roof massing, central projection, terrace, entry steps, balcony rail and brown-brick/dark-tar palette read correctly. But the modified-cross plan is approximated by bbox blocks over an 854.8 m2 complex footprint, vertical wood board is only dark accent panels, and the garage/balcony projection is crude. Regression/detail: window rhythm is regular and not over-complicated; no spurious dormers/chimneys/signage; silhouette correctly flat with no spire/statue confusion.
