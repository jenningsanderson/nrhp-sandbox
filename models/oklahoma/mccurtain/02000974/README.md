---
nrhp_ref: 02000974
name: Rouleau Hotel
state: oklahoma
county: mccurtain
city: Idabel
address: 20 E. Main St.
gers_id: 2b0f8a3e-fc06-4bcc-ab39-ed37a5c1f6f2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.82742561
lat: 33.89561138
eave_height_m: 11.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000974.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000974.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000974
sculpt: sculpt.py
anchor:
  lon: -94.82742561
  lat: 33.89561138
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ecbe6378ecb457c0771a1f1ca2f24040500537adefb457c060cd5c3bacf240409bc18476f3b457c05673caeda8f240402b0cdb60f2b457c0c9682e81a5f24040893952c7f4b457c047342669a3f24040c4db3983f5b457c0e70b10bba5f2404040c9d3a8f6b457c094cb35bba4f24040e1c336f3f5b457c0e8e96d7da2f24040e5b3e155fbb457c032c280ca9df240404b260230f9b457c0b9a40f0297f24040ecbe6378ecb457c0771a1f1ca2f24040
  bbox:
  - -94.8278403
  - 33.8952334
  - -94.826933
  - 33.8958811
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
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

# 02000974 — Rouleau Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1916-17 three-story red-brick Commercial Style hotel, 50x140 ft, recessed glass first-floor porch between four square brick columns, clerestory band, four paired 6/1 windows per upper front floor between brick piers, cast-stone string course, corbelled parapet, plain east/north/west elevations with single 6/1 windows, rear iron fire escape. Photos 1-2 viewed.

## Match decision

Chosen GERS `2b0f8a3e-fc06-4bcc-ab39-ed37a5c1f6f2` v2, score 90.0, dist 0.0 m,
area 2459.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint but footprint 2459m2/81x39m is merged oversize vs 650m2 hotel; model is nomination 15.2x42.7m block offset toward NRHP point within merged polygon, identity_held merged-footprint.
Anchor = footprint ring vertex-mean (-94.82742561, 33.89561138), never the NRHP point
(-94.82710571499996, 33.89572226800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×42.7 m block on footprint axes
   (u at 180°, front at +v, centre offset -29,-12 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): deepened red-brick palette, enlarged paired upper windows and porch piers, added clerestory band, corbelled parapet teeth, rear fire-escape platforms/rails and sign panel; merged-footprint identity remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 11.0 m / total 12.0 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 02000974 Rouleau Hotel
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: merged oversize footprint 2459m2/81x39m vs 50x140ft hotel (650m2); nomination-sized block is offset within merged polygon and red brick renders pale
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story block with paired upper windows, string course, corbelled parapet and recessed first-floor porch columns are coded, but front elevation barely reads in render, clerestory/fire escape weak, materials wrong tone. Identity_held merged footprint.
Regression/detail check: Paired 6/1 windows regular, no spurious dormers/chimney; parapet detail weak, signage absent.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: merged oversize footprint 2459m2/81x39m vs 50x140ft hotel (650m2); nomination-sized block is offset within merged polygon and red brick renders pale
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (deepened red-brick palette, enlarged paired upper windows and porch piers, added clerestory band, corbelled parapet teeth, rear fire-escape platforms/rails and sign panel; merged-footprint). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
