---
nrhp_ref: 78003212
name: Nevada State Printing Office
state: nevada
county: carson_city
city: Carson City
address: 101 S. Fall St.
gers_id: 4d7f68c5-54ca-43fa-a0cd-1c887301cc84
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76494257692308
lat: 39.163766153846154
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003212
anchor:
  lon: -119.76494257692308
  lat: 39.163766153846154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000685e0ebbeff05dc0d769a4a5f29443407fa0dcb6eff05dc029965b5a0d954340e6eac726f9f05dc0f911bf620d954340cea8f92af9f05dc02288f3700295434010ccd1e3f7f05dc02288f3700295434010ccd1e3f7f05dc08fa67a32ff9443403aaddba0f6f05dc08fa67a32ff9443403aaddba0f6f05dc079e6e5b0fb94434094128255f5f05dc079e6e5b0fb94434094128255f5f05dc0bc3d0801f9944340bff38b12f4f05dc0bc3d0801f9944340a7b1bd16f4f05dc0dbbe47fdf5944340813ffcfcf7f05dc0dbbe47fdf594434069fd2d01f8f05dc0548b8862f2944340edf5ee8ff7f05dc0548b8862f2944340edf5ee8ff7f05dc062a1d634ef944340350a4966f5f05dc062a1d634ef944340350a4966f5f05dc03672dd94f2944340a20e2bdcf2f05dc066f6798cf2944340a20e2bdcf2f05dc045bc75feed944340ee5d83bef4f05dc045bc75feed944340d61bb5c2f4f05dc07dcd72d9e8944340de5a26c3f1f05dc07dcd72d9e8944340de5a26c3f1f05dc08e041a6cea944340b5fb5580eff05dc08e041a6cea944340b5fb5580eff05dc0d769a4a5f2944340685e0ebbeff05dc0d769a4a5f2944340
  bbox:
  - -119.765208
  - 39.163356
  - -119.764618
  - 39.164471
publishable: false
footprint_problem: merged-oversize
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003212 — Nevada State Printing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Nevada State Printing Office, 101 S Fall. NPS Text Section 7 (McKee 1972) + Photos viewed. About 68x72 ft, roughly L-shaped, two stories, rock-faced sandstone ashlar (27 one-foot courses to frieze), segmental-arched doorways/windows with dressed voussoirs/keystone/trim, glazed transoms + double doors, 1/1 double-hung, gabled roof each wing, moulded wooden cornice returning at gable corners, paired ornamental brackets + moulded frieze panels.

## Match decision

Top score 90, point-in-footprint, but footprint 4588 m2 / 51x123 m is merged state complex (merged flag). Model is the 68x72 ft L building only, centred offset toward NRHP point (E 5 m, S 11 m from anchor); placement provisional.
Anchor = footprint ring vertex-mean (-119.76494257692308, 39.163766153846154),
never the NRHP point [-119.76487544999998, 39.163668020000046]. Footprint 4588.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 11.2 m. Eave 8.6 m = 27 courses + frieze; ridge 11.2 m gabled wings photo proportion; Overture 8.74 m matches eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

Gable oculi (E/N/W discs), dressed trim/sill bands on all elevations, denser paired brackets, S frieze panels. Merged state-complex footprint flag/provisional placement kept, footprint score not raised on merged polygon.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 78003212 Nevada State Printing Office

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/4/2 = 3.10
Verdict: HELD
Largest discrepancy: Model is 68x72 ft L building placed inside 4588 m2 merged state-complex footprint; segmental voussoirs/keystones, bracketed cornice and gable oculus are simplified/absent.
footprintProblem: merged-oversize

## Assessment
Rock-faced sandstone two-story L massing, gabled wings and arched openings read; placement offset toward NRHP point is provisional.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Split/obtain building footprint, add oculus, dressed trim, paired brackets/frieze panels; do not raise footprint score on merged polygon.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Gable oculi, dressed trim, paired brackets and frieze panels added, but model remains a 68x72 ft L building placed inside 4588 m2 merged state-complex footprint; rear wing blank and openings X-textured.
footprintProblem: merged-oversize

Assessment: Rock-faced sandstone two-story L massing, gabled wings and segmental-arched openings read vs photo.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
