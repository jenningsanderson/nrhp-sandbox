---
nrhp_ref: '100012335'
nrhp_refs_all:
- '100012335'
name: Methodist Episcopal Church of Union
state: oregon
county: Union
county_slug: union
city: Union
address: 667 N Main Street
gers_id: bd20f3f3-27b2-4cd5-8c2d-6cb47f566d38
status: finished
publishable: true
held_reason: null
lon: -117.86501727619047
lat: 45.21314818571428
eave_height_m: 5.55
total_height_m: 15.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012335
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: ML footprint 48.2x23.5m/711m2 stepped outline vs ~6350sqft building; shape matches
    church+1955 hall plan
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: publishable (substitute source labelled). | Verdict: **publishable**.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100012335.py
model_file: models/oregon/union/models-by-gers/bd20f3f3-27b2-4cd5-8c2d-6cb47f566d38.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -117.86501727619047
  lat: 45.21314818571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000ee0912db5d775dc0b3165575459b464077a801de5d775dc04ef5bfb7449b46409746825f59775dc0fbc85290449b46407fedaa5159775dc0cf3d35a8479b46402133614557775dc005c7c095479b46403359373957775dc08de612584a9b4640f1f3df8357775dc04b25975a4a9b46407476d77e57775dc0f796cd774b9b4640af88505b59775dc003cfbd874b9b464067c2e56759775dc0f9fe61a6489b4640a77455455d775dc03aeeefc7489b46401ed665425d775dc028976b76499b4640ac8db1135e775dc06353f87d499b4640a671b90b5e775dc074e6c3584b9b4640e19a3bfa5f775dc0aa9d616a4b9b46402878afff5f775dc0f2f33a3d4a9b46402e1b423a61775dc081ae22484a9b4640ce12094b61775dc083d4377a469b46407c31efcc5f775dc035dbcb6c469b4640998fb5d05f775dc0e8cdf286459b4640ee0912db5d775dc0b3165575459b4640
  bbox:
  - -117.8653133
  - 45.2130299
  - -117.8646987
  - 45.2132425
  index_anchor_offset_m: 1.3
---

# 100012335 — Methodist Episcopal Church of Union

667 N Main Street, Union, Union County, Oregon.

Status **finished**. GERS `bd20f3f3-27b2-4cd5-8c2d-6cb47f566d38`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100012335.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

ML footprint 48.2x23.5m/711m2 stepped outline vs ~6350sqft building; shape matches church+1955 hall plan

## Gaps

- Nomination photos are substitute SHPO copies, not NPS photo PDF - labelled in materials; never claimed NPS-photo-reviewed
- ML footprint stepped/oversize (711m2 vs ~590m2 floor area): rooted as-is; hall/church junction and E wing partly covered by hall, simplified
- Stained-glass tracery/imbrication pattern simplified to colour/shingle masses
- Render1 viewed: hall read as tall red brick (siding hidden inside footprint walls), hall N windows floated over notch, amber gable windows oversize - hall siding rects proud of brick, windows only on real walls, amber reduced, brick/roof softened for render2

## Judge / review summary

Review verdicts: Verdict: publishable (substitute source labelled). | Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100012335 Methodist Episcopal Church of Union — manual review**

Verdict: publishable (substitute source labelled).
Sources: NPS cache .bad/not digitized — NOT NPS-photo-reviewed. Substitute: Oregon SHPO signed nomination SG100012335 read (Section 7) + Photographs 1–8 viewed; OPRD newsroom summary. URLs in metadata materials.
Evidence: 1905, 2.5-story Late Gothic Revival, Greek-cross plan, steep intersecting cross-gables, stone foundation, red brick, imbricated-shingle gables/belfry, NW belltower (double-door entrance, paired lancets, slatted belfry, pyramidal roof + finials), stained-glass lancets; 1955 Fellowship Hall E, 1-story side-gabled brick/siding, peak ≈ church eaves.
Footprint: ML outline 48.2×23.5 m/711 m² stepped, church+hall shape matches plan; rooted as-is. Eave 5.55, ridge 10.15, finial 15.45 (Overture 5.03 ≈ hall/eave).
Iterations: render1 hall read tall red brick, N windows floated over notch, amber windows oversize → hall siding rects proud of brick, windows only on real walls, amber reduced, colours softened; render2 siding raised above eave. Remaining red hall wall in render is painter depth-sort artifact (siding geometry is proud in glTF).
Gaps: tracery/imbrication simplified; E wing partly covered by hall; hall/church junction simplified.

### Independent review — iteration 3
Reviewer did not sculpt this model. Sources: substitute Oregon SHPO SG100012335 text read (Section 7) + Photographs 1-8 viewed (NPS cache .bad), render2 viewed; fixed largest discrepancies in `pipeline/manual/100012335.py`, reran with argument `3`, viewed render3.
Verdict: **publishable**.
Fixes: Church cross-gable/tower roof grey to brown composition shingle, stained glass softened pale (amber gable windows removed), hall roof separate metal grey-brown, white lap-siding upper band added on hall north facade (substitute photos 1-8, esp. 2/7).
Remaining: Substitute SHPO source labelled, not NPS-photo-reviewed; ML footprint stepped/oversize rooted as-is; hall/church junction simplified; painter render3 overdraws hall siding/brick (geometry proud in glTF).
Renders: render1, render2, render3.
