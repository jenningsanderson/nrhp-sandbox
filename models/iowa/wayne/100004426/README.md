---
nrhp_ref: '100004426'
name: Hotel Rea
state: iowa
county: Wayne
city: Corydon
address: 207 W. State St.
gers_id: b04dbb22-c65a-4a28-a17d-7bec71cb91c3
status: held
held_reason: "Substitute evidence only (nomination not digitized): hotel red brick/frieze/cornice now read, but adjacent bank renders as a whole cream block (only its cornice should be tan) and porch columns read dark/thin; outline merges hotel+bank, split estimated, porch outside outline."
footprint_problem: too-big
lon: -93.3193974
lat: 40.75799887
eave_height_m: 8.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004426
  nomination_digitized: false
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "Substitute evidence only (nomination not digitized): hotel red brick/frieze/cornice now read, but adjacent bank renders as a whole cream block (only its cornice should be tan) and porch columns read dark/thin; outline merges hotel+bank, split estimated, porch outside outline."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.3193974
  lat: 40.75799887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000090000005b96afcb705457c03db7d09508614440fa6afde3735457c0193d128a086144407dedf4de735457c0c245387705614440eed34c52745457c02d866176056144409bd5f14e745457c0e1acd22703614440e7d6b5076b5457c08ddc894803614440f913950d6b5457c06265d938076144409d572bc9705457c06d6fb724076144405b96afcb705457c03db7d09508614440
  bbox:
  - -93.3195997
  - 40.7579088
  - -93.3190326
  - 40.7580745
publishable: false
---

# 100004426 - Hotel Rea

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

Nomination Text/Photos NOT digitized at NPS pdfhost (placeholder PNG returned 2026-12-31). Substitute evidence: preparer summary (AKAY Consulting: built 1898 by Everett A. Rea concurrent with adjacent bank building, bank second floor originally hotel rooms, Late Victorian, rehabilitated/reopened 2019), NPS data (Architecture/Commerce, Italianate), and exterior photographs viewed: two-story red brick, white-columned sidewalk porch with HOTEL REA frieze, tall ground-floor windows/central door, arched upper windows under decorative cornice; adjacent bank with tan cornice to the east. Match: candidate b04dbb22 point-in-footprint, 702.8 m2. footprintProblem: outline merges hotel + adjacent bank into one 47.8 m row (porch over sidewalk outside outline); hotel/bank split at u=15 estimated from photographs, rear NW bump modelled as hotel rear wing.

Footprint: Overture 2026-12-16.0 GERS `b04dbb22-c65a-4a28-a17d-7bec71cb91c3` v1,
702.8 m2. Anchor is the footprint ring vertex-mean
(-93.3193974, 40.75799887), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination digitized at NPS pdfhost: false
(placeholder PNG returned; substitute sources used and labelled above; Mapillary panorama search returned no coverage at this site).

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.00 (massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 2.5, footprint fit 2.5); footprint_problem: too-big; status: held. Largest discrepancy: Substitute evidence only (nomination not digitized): walls pale tan vs two-storey red brick; HOTEL REA frieze and decorative cornice missing, though white-columned sidewalk porch and arched upper windows read. Outline merges hotel+adjacent bank into 47.8 m row, split at u=15 estimated, porch outside outline. Fixes: Redden brick, add frieze lettering band/cornice and tan-cornice bank distinction; verify hotel/bank split from imagery/nomination when digitized. Regression/detail: Upper arched windows regular; flat-roof row silhouette correct, no invented tower. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Reddened brick (WALL 0.45/0.18/0.12, wall factor now written); HOTEL REA frieze band with stylised raised lettering blocks, decorative cornice brackets, porch fascia and heavier white columns; adjacent bank given distinct lower tan cornice. Regression: arched upper windows regular; hotel/bank split still estimated from substitute evidence. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 2.5); footprint_problem: too-big; status: held; publishable: false. Prior mean 3.00 (+0.20). Largest discrepancy: Substitute evidence only (nomination not digitized): hotel red brick/frieze/cornice now read, but adjacent bank renders as a whole cream block (only its cornice should be tan) and porch columns read dark/thin; outline merges hotel+bank, split estimated, porch outside outline. Fixes: Return bank walls to brick with tan cornice only, whiten/thicken porch columns, make HOTEL REA lettering legible; verify hotel/bank split. Regression/detail: Improved features/materials (+0.5/+0.5); regression: bank wall colour over-distinguished to cream. Arched upper windows regular, flat-roof row silhouette correct. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
