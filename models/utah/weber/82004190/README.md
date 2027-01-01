---
nrhp_ref: 82004190
name: Smyth, Dennis A., House
state: utah
county: weber
city: Ogden
address: 635 25th St.
gers_id: 87e1fa3b-7488-4758-b5fe-dfad09d9dfea
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.96371367
lat: 41.22030858
eave_height_m: 7.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004190
anchor:
  lon: -111.96371367
  lat: 41.22030858
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000d60bf43faffd5bc0034d3a80349c44405faae342affd5bc047205ed72f9c4440e9c4d44cadfd5bc0eeee01ba2f9c4440bfbbf0deacfd5bc058e77349309c4440361d01dcacfd5bc06a38c027319c4440f5a0a014adfd5bc01cc98a86319c4440c5a9d6c2acfd5bc00a8cab80319c4440668a94c1acfd5bc0bdd4be6f329c4440fba58f0aadfd5bc0bdd4be6f329c444072f096f5acfd5bc09fbb13a2329c4440301812e6acfd5bc0ce9bd4e1329c4440a87922e3acfd5bc081fe8c1c339c444078f585ebacfd5bc02757676b339c4440426cfafdacfd5bc0f1fbeda1339c4440dd5ed218adfd5bc0aa6395d2339c4440d770ec34adfd5bc0c2d375f2339c44408abc9b5dadfd5bc01b05d20f349c444084ceb579adfd5bc080400c19349c4440fb2fc676adfd5bc0c22f9a3a349c444024af7378adfd5bc0031f285c349c44403c084b86adfd5bc0eb0a6c84349c44404e5c339eadfd5bc01bbd1aa0349c44405aab2cc0adfd5bc07af365b3349c44400c7e761baffd5bc0a47213b5349c44401dd25e33affd5bc01bbd1aa0349c4440d60bf43faffd5bc0034d3a80349c4440
  bbox:
  - -111.9638221
  - 41.2202065
  - -111.9636692
  - 41.2203585
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004190 — Smyth, Dennis A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Dennis A. Smyth House: two-story brick Victorian Eclecticism, coved Mansard roof, monumental rounded NE bay with slender round-arch windows both stories, two distinctive towers (north conical roof+finial, east bellcast hip+Moorish dome) each with first-floor entrance porch + second-story balcony on columns, rounded NW corner, leaded/stained glass. Photo p.1 viewed (rounded bay center, conical tower right). Painted white/black slate noted in text; model uses brick tone from photo.

## Match decision

REASSIGNED: top candidate west (477 m2, score 36.2) rejected as neighbouring merged block; second candidate east (191 m2, 5.3 m, score 34.7) accepted - its outline has the rounded bay/tower form documented, size matches house. Identity_held for reassignment.
Anchor = footprint ring vertex-mean (-111.96371367, 41.22030858),
never the NRHP point [-111.96386922399995, 41.22035442600003]. Footprint 191.3 m2,
dist 5.3 m, score 34.7, sources ['OpenStreetMap'],
name None. Candidates considered: [(36.2, 3.8, 477.3, None), (34.7, 5.3, 191.3, None), (5.5, 34.5, 68.9, None), (0.0, 49.7, 187.0, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 7.0 m, total 13.5 m. Eave 7.0 m, total 13.5 m from Section 7/photos scale vs footprint; Overture height None floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: painted-white walls / black-slate roof per text, rounded bay arched windows both stories, north conical + east Moorish-dome towers each with porch/balcony/rail, per-floor arched windows. Reassigned match still unproven.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 82004190 — Smyth, Dennis A., House

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/2/3/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Monumental rounded NE bay, second (Moorish dome) tower, balconies and coved Mansard do not read; brick palette contradicts painted-white/black-slate text; reassigned match (top candidate rejected) unproven by cache.
footprintProblem: unsure-match
Fix instructions: Prove reassignment; rebuild rounded bay with round-arch windows both stories, both towers with porches/balconies, correct painted palette.
Regression check: Conical tower retained stage1->3; bay/dome detail regressed to blobs; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/4/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Reassigned match unproven (top candidate rejected); balconies are floating black slabs, Moorish dome tower tiny, coved Mansard reads as flat black roof.
footprintProblem: unsure-match
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Painted-white/black-slate palette now matches text, monumental rounded bay with arched windows both stories, conical tower and per-floor arched windows read. Identity-held stays HELD.
