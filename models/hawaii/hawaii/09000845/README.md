---
nrhp_ref: 09000845
name: Pua Akala Cabin
state: hawaii
county: Hawaii
city: Hilo (Hakalau NWR)
address: Papa'ikou ahupua'a, Hakalau NWR
gers_id: 236b8df9-fdbc-4085-9349-2d6110ff9625
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized; footprint undersize vs documented
  cabin+kitchen wing, wing not modelled
lon: -155.33182925
lat: 19.78719975
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000845.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000845.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000845
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized; footprint undersize vs documented
    cabin+kitchen wing, wing not modelled
  sculptor_agent: 6c01d218-1250-4736-b9c9-7dcbe2662e3b
  judge_agent: 3e502f40-10d8-4cc6-9d80-1776b2edf474
  fix_agent: f5cee1ca-cb0e-46a5-94dd-b033e9954551
  rejudge_agent: 8cd5ae3b-63c4-4cb2-82f2-4bf7e7d13663
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.33182925
  lat: 19.78719975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007ae40f069e6a63c07f33315d88c933407fa1478c9e6a63c0c6dff60489c93340d8d2a3a99e6a63c069a7e67283c93340c7f484259e6a63c0c3f2e7db82c933407ae40f069e6a63c07f33315d88c93340
  bbox:
  - -155.331868
  - 19.787153
  - -155.33179
  - 19.787247
publishable: false
---

# 09000845 - Pua Akala Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

NPS Text/Photos NOT DIGITIZED (both 1,965-byte placeholder PNGs). Substitute: USFWS 2021 PWS description - 1883 single-story box-frame side-gable cabin, koa plank construction, wood-shingle exterior cladding, corrugated-metal roof, wood-post foundation, wood multi-light single-hung sash (some sliding), front entry under inset porch roof, rear enclosed porch, original portion 35x27 ft plus kitchen wing/bathroom 1930-50.

## Match decision

Chosen 236b8df9 (64.0 m2, point-in-footprint, polygon-overlap 1.00, score 120): 9.6x6.8 m ML rectangle at 81 deg. Smaller than documented 35x27 ft (10.7x8.2 m) original + kitchen wing, so footprint likely captures main cabin roof only / partial ML outline - flagged undersize, kitchen wing not modelled. Only other candidate is 262 m away (487.9 m2), rejected.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.

## Palette / heights

Eave 2.9 m, total 4.6 m (evidence in sculpt.py/README above).

## Gaps

No nomination text/photos digitized; form from USFWS substitute description, no photo viewed. Front orientation, colours (koa brown/grey metal), window rhythm inferred - low confidence, judge should weigh. Shingle cladding approximated by clapboard texture.

## Stage 5 (fix round, re-judge pending)

Largest discrepancy is unverifiability, and it is only partly fixable:
the NPS nomination is still not digitized and no photo/floorplan was
viewable in the cached evidence, so front orientation and window rhythm
remain unverified and were not re-invented. Substitute evidence was
strengthened from the USFWS 2021 PWS text (via GovTribe copy): original
portion 35x27 ft plus a 25 ft kitchen wing and bathroom (1930-50), 16
windows / 12 doors total, front windows A-C are 6/6 single-hung sash,
rear open shed between kitchen wing and rear porch. The kitchen wing
is still NOT modelled, deliberately: the GERS footprint (64 m2) is
smaller than the documented original portion alone, so it captures at
most the main cabin; the wing's position/orientation relative to that
footprint is not documented in any evidence available here, and
modelling it would invent massing outside the footprint. Fixes applied
within the evidence: cladding texture switched from clapboard to a
staggered-course pattern approximating wood shingle (the shared library
has no shingle pattern; its "stone" course pattern is the closest);
multi-light 6/6 muntin bars (2 vertical, 3 horizontal incl. meeting
rail) added over every modelled window; solid foundation skirt replaced
with discrete wood posts, floor raised to 0.35 m, open beneath; inset
porch roof lowered to tuck under the main eave instead of intersecting
it. Recorded discrepancy not forced: PWS documents three front windows
(A-C) where the model has two front windows plus the entry door; their
placement is not documented in text available here, so no third window
was invented. Quality verdict unchanged (HELD, re-judge pending).

## Judge reviews

# JUDGE — 09000845 Pua Akala Cabin

Independent judge (did not sculpt). Agent identity note: independent judge (did not sculpt); sculptor was a different agent (see README front matter).

Evidence: NOT DIGITIZED: NPS Text and Photos PDFs are both 1,965-byte placeholders; no nomination text/photos exist to judge against. Substitute USFWS 2021 description as summarised in README only; no photo viewed. Render + opposite elevation viewed. Scores penalise unverifiability, not just geometry.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Single-story side-gable cabin massing plausible from substitute description, but kitchen wing/bathroom addition (1930-50) not modelled and original portion alone is documented 35x27 ft vs modelled 9.4x6.8 m. |
| Openings/bays | 2.5 | Window/door rhythm (front door + 2 windows, 3 rear, 2 per end) is invented: no photo or text verifies count, placement, sash type, or which elevation is front. Multi-light sash not expressed. |
| Features | 2.5 | Inset front porch + rear enclosed porch present in principle, but porch roof intersects main roof awkwardly, columns/steps generic, orientation unverified. |
| Materials/color | 2.5 | Koa-brown/grey-metal palette inferred, no colour evidence; wood-shingle cladding approximated by clapboard texture, contrary to substitute description. |
| Footprint fit | 2.5 | Footprint rectangle matched exactly, but at 64 m2 it is smaller than documented original + wing, so it likely captures main roof/partial ML outline only; identity of extent unverified. |

Mean: 2.60 — Verdict: **HELD** (pass bar mean>=3.5, none<3, footprint>=3).

Largest discrepancy: Unverifiable form with missing kitchen wing: footprint/model capture only part of the documented building and no digitized evidence confirms orientation or openings.

Specific fix instructions:
- Obtain USFWS/Hakalau photos or HABS-style record before iterating geometry; verify front orientation, porch form, window rhythm, colours.
- Model kitchen wing/bathroom addition or record with evidence why footprint excludes it; switch cladding texture to wood shingle; express multi-light sash.

Regression/detail pass: Window regularity: regular but invented. Silhouette: porch-roof/main-roof junction over-complicated vs simple inset porch. No regression vs prior round assessable.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: NOT DIGITIZED — NPS Text and Photos PDFs are both
1,965-byte placeholders; no nomination text/photos exist to judge against.
Substitute USFWS 2021 PWS description as summarised in README only
(incl. stage-5 additions: 25 ft kitchen wing, 16 windows/12 doors, front
windows A-C 6/6); no photo viewed. Viewed `render.png` (front/porch) and
opposite (rear enclosed porch) elevation rendered from `candidate.gltf`
(= stage-5, hash-identical); compared with `rounds/stage-3.gltf`.
Scores penalise unverifiability, not just geometry.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Single-story side-gable cabin, porch roof now tucked under main eave. Kitchen wing/bathroom addition (1930-50) still not modelled; original portion alone documented 35x27 ft vs modelled 9.4x6.8 m. Deliberate (footprint/evidence), but the documented building is incomplete. |
| Openings/bays | 3.0 | 6/6 multi-light muntins now expressed on every window. Rhythm still invented/unverified: model has 2 front windows + door vs PWS three front windows A-C, and ~9 modelled windows vs 16 documented; front orientation unverified. |
| Features | 3.0 | Discrete wood-post foundation, floor raised/open beneath, front porch and rear enclosed porch present. Porch is an applied shed on posts, not the documented inset porch; columns/steps generic. |
| Materials/color | 3.0 | Cladding switched clapboard -> staggered-course shingle approximation per substitute description. Koa-brown/grey-metal palette still inferred with no colour evidence; shingle reads only as texture, not form. |
| Footprint fit | 2.5 | Unchanged: 64 m2 rectangle matched exactly but smaller than documented original + wing, so it likely captures main roof/partial ML outline only; extent identity unverified. |

Mean: 2.90 — Verdict: **HELD** (pass bar mean>=3.5, none<3, footprint>=3;
footprint 2.5 fails).

Largest remaining discrepancy: Unverifiable, incomplete form — missing
25 ft kitchen wing and a footprint smaller than the documented original
portion, with no digitized evidence for orientation, openings, or colour.
Fix requires USFWS/Hakalau photos or a HABS-style record, not more
invented geometry.

Regression/detail pass vs stage-3: No regression — muntin bars are regular
on every window (triangles 434 -> 1118, all evidence-based), bounds
unchanged, porch-roof junction simplified. A triangular artefact on one
rear window persists from stage-3, not introduced by the fix.
