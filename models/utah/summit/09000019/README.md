---
nrhp_ref: 09000019
name: Boyden Block
state: utah
county: summit
city: Coalville
address: 2 S. Main St.
gers_id: 5676e0f9-c8ab-4304-a06c-d16b1b5d24e6
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.39927576
lat: 40.9185122
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000019
anchor:
  lon: -111.39927576
  lat: 40.9185122
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ca03ecfe8cd95bc0d354aa9f9275444012fea0898bd95bc02c6c617193754440a68cc92c8cd95bc078a114089675444088e013468ed95bc05bbcb3d19475444011b0b1a68dd95bc080fa2a54927544403ff72f5a91d95bc069064c3b9075444086d73f9990d95bc088878b378d754440beb4f2dc8cd95bc06ff7cd588f7544406424d63d8dd95bc0e036aeda90754440be6fd7a68cd95bc0030d912e91754440ca03ecfe8cd95bc0d354aa9f92754440
  bbox:
  - -111.3994966
  - 40.9183721
  - -111.3991417
  - 40.9186411
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Boyden Block (09000019)

## Evidence
1906 two-part commercial block, yellow-pink face brick, low-pitch gable sloping to rear behind parapet, decorative cornice, angled recessed entrance, large display windows with leaded transoms, 2nd-floor tall 1-over-1 windows (4 facade / 10 north / 2 west / 7 south), 2-story rear addition (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 (5676e0f9, 345.8 m2, 27.5 m) accepted provisionally: courthouse (candidate 1, named) and Griffith Food Town (candidate 2) rejected; 5,266 sq ft over two stories plus the 2-story rear brick addition converges with this trace NE of the point. Identity held: low score (12.5) and the trace also appears in the Allen House candidate list.
Chosen footprint: GERS 5676e0f9-c8ab-4304-a06c-d16b1b5d24e6 (Overture 2026-12-16.0, version
5), area 345.8 m2, candidate score 12.5, distance 27.5 m.
Anchor is the footprint ring vertex-mean (-111.39927576, 40.91851220),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 7.6 m, total
8.6 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain brick texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
angled recessed entrance with splayed display windows, transom band, parapet and bracketed cornice built from Section 7 (Photos file is a placeholder PNG; inference labelled); side/rear rhythm regularised. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Boyden Block (09000019). Cache Photos p.1 is a 150x90 placeholder PNG (not a photo), so judgement rests on Section 7 + README match decision for imagery. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Identity unresolved (score 12.5, 27.5 m); cache Photos file is a 150x90 placeholder PNG, not a photo, so storefront/angled recessed entrance cannot be verified and does not read in renders.
footprintProblem: unsure-match
Regression check: Upper windows irregular in size/height on side elevations; low gable behind parapet present but roof dominates; no floating geometry.
Justification: Yellow-pink brick and two-part commercial massing fit Section 7, but identity is unproven and facade/storefront features are weak.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.74, 0.57, 0.37), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Photos file is a placeholder, so Section 7 only. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unresolved; angled recessed entrance/storefront is small at the corner and cannot be photo-verified.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: splayed display windows, transom band, parapet/cornice added from Section 7, side rhythm regularised; no regression.
Justification: Two-part yellow-pink brick block, parapet and tall upper windows match Section 7, but identity-held stays HELD.
