---
nrhp_ref: '86001083'
name: Hotel Aldridge
state: oklahoma
county: seminole
city: Wenoka
address: Third and Wenoka Sts.
gers_id: f4d6c6f4-b198-4f9c-9a3a-b6a4a1b85e18
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.49101779
lat: 35.15717857
eave_height_m: 13.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001083
sculpt: sculpt.py
anchor:
  lon: -96.49101779
  lat: 35.15717857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000086353a8c6e1f58c00df736a22094414025242df0701f58c013fc2598209441404970d9d7701f58c0920c946f11944140354c231c691f58c03e3c4b90119441407108b023691f58c0b9a7ab3b1694414046216ef36b1f58c0952ded2f169441403a0087f56b1f58c0dc91fb6717944140edc1ffb16b1f58c00611a969179441405e1e21b96b1f58c0ec8e20f01b9441401cbc653d6b1f58c0aacda4f21b9441405878f2446b1f58c02539059e2094414069ddabfb6c1f58c0e97c78962094414010da61026d1f58c03bdff4d324944140d65757056a1f58c0f3188ae0249441402f72aa106a1f58c090decbd82b9441405bdbca01711f58c037ad6fbb2b944140cc20e3f6701f58c02fd516e8249441402d32f0926e1f58c029d027f22494414086353a8c6e1f58c00df736a220944140
  bbox:
  - -96.491272
  - 35.156782
  - -96.49079
  - 35.157588
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001083 — Hotel Aldridge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Four-story brick hotel, patterned brick frieze under cornice, regular upper windows (paired narrow/large), ground storefronts with awnings wrapping corner (photo). Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `f4d6c6f4-b198-4f9c-9a3a-b6a4a1b85e18` v4, score 90.0, dist 0.0 m,
area 2753.2 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
awaiting judge; 2753m2 footprint merged/oversize vs hotel block, identity in footprint but footprint_problem merged. Anchor = footprint ring vertex-mean (-96.49101779, 35.15717857), never the NRHP point [-96.49112624899999, 35.156819591000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted 69.1×39.8 m block on footprint PCA axes (u at -78.3°,
   bbox scaled to footprint area), flat roof, 4 storey(s).
2. Openings: 7 front bays, 12 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 13.6 m / total 14.6 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): patterned frieze panels + corner-wrapping storefront awning/windows made readable; brick darkened. Merged/oversize footprint unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 86001083 Hotel Aldridge
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: merged/oversize footprint 2753m2 vs hotel block; patterned frieze/cornice and corner storefront awnings barely read, brick pale
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Four-story hotel mass with regular paired upper windows present, identity in footprint but footprint problem merged.
Regression/detail check: Upper windows regular paired, awnings weak, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: merged/oversize footprint 2753m2 vs hotel block; patterned frieze/cornice and corner storefront awnings barely read, brick pale
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (patterned frieze panels + corner-wrapping storefront awning/windows made readable; brick darkened. Merged/oversize footprint unchanged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
