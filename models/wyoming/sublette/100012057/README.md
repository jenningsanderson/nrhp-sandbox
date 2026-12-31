---
nrhp_ref: '100012057'
name: Emerson School
state: wyoming
county: Sublette
city: Boulder
address: 342 East Fork Big Sandy Road
gers_id: 6b798ae0-33a7-4d81-9598-db3561beeaa9
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; detail provisional: nomination not digitized, roof/openings
  inferred'
lon: -109.50563149999999
lat: 42.618111999999996
eave_height_m: 3.0
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012057
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.5
  - 4.5
  footprint_fit: 4.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; detail provisional: nomination not digitized, roof/openings
    inferred'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.50563149999999
  lat: 42.618111999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000006bb8c83d5d605bc06806f1811d4f45400150c58d5b605bc00341800c1d4f45407e71a94a5b605bc0793d98141f4f4540e8d9acfa5c605bc0de02098a1f4f45406bb8c83d5d605bc06806f1811d4f4540
  bbox:
  - -109.505691
  - 42.618074
  - -109.505572
  - 42.61815
publishable: false
---

# 100012057 - Emerson School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures, Mapillary not used. Index/county README are the coordinator's; not
touched here. Status: **PENDING-JUDGE**.

## Evidence

NPS Text+Photos NOT digitized (2025 listing; 1,965-byte placeholders). Substitute evidence: Sublette County Historic Preservation Board + Pinedale Online 2025-08-18 (one-room log building c.1909, operated 1914-1959 at current Zembo Ranch location, restored, excellent condition, listed 2025-08-04); Front Range Research Associates (1917 Emerson School in their dating, one-room log, Criterion C). Sole candidate inside NRHP polygon.

## Match decision

Sole candidate accepted: 0.7 m from NRHP point, polygon-overlap 1.00, score 69.3, 60.4 m2, 8.6x7.0 m - identity strong, no competing footprint.

## Stages

1. Massing: footprint-locked masses + roof form (see sculpt.py STAGE1).
2. Openings/features: doors/windows/identity features (STAGE2).
3. Materials/refinement: trim, bands, palette details (STAGE3). Candidate = stage 3.

## Palette / heights

Weathered log walls, grey-brown gable roof. Eave 3.0 m, ridge 4.7 m, chimney 5.5 m, all estimated.

## Gaps

- ROOF/OPENINGS INFERRED: gable form, west door, window pattern, chimney are typical one-room log school estimates, NOT nomination/photo evidence. Re-sculpt when nomination digitizes.

## Stage 5 — judge fix round (2026-12-30, pending re-judge)

Judge (stage 3, mean 2.8, HELD; see JUDGE.md) largest discrepancy:
entire identity layer conjectural (no digitized nomination/photos).
Stage-5, candidate = stage 5 (`rounds/stage-5.gltf`), status
**pending-rejudge** (not self-judged), still HELD:

- Evidence search this round: web (Sublette County Historic
  Preservation Board; Pinedale Online 2025-08-18; Front Range
  Research) confirms one-room log c.1909, operated 1914–1959, restored,
  excellent condition, but gives no facade description; image search
  returned unrelated Emerson Schools; Mapillary pano search within
  500 m returned 0. No dated exterior photograph obtained — see cache
  note `100012057-evidence-note.md`. Re-sculpt from nomination/photos
  when digitized remains the owed fix.
- Every inferred element stays labelled INFERRED: gable roof
  form/pitch, west gable-end door + stoop, 3 south + 2 north + 1 east
  windows, chimney position/height, eave/ridge heights (3.0/4.7 m),
  grey-brown roof covering. None is presented as evidenced.
- Documented material made legible: horizontal log courses on all
  elevations (was flat clapboard-textured panels) and corner log-ends
  reduced to realistic alternating protrusion (was exaggerated boxes).
- Render from SW showing west gable door + south side, titled as
  inferred. Anchor unverified; identity plausible/unverified.

## Judge reviews

# Judge — 100012057 Emerson School (stage 3)

Independent judge, not the sculptor. Evidence: NPS Text/Photos PDFs in cache are
1,965-byte not-digitized placeholders, so there is no Section 7 or photo to judge
against; substitute county/press evidence in README (one-room log school c.1909)
and the stage-3 render only. White triangular shards in the render are render
artifacts, not geometry, and were not scored.

Identity flag: IDENTITY PLAUSIBLE / UNVERIFIED — sole footprint inside the NRHP
polygon (0.7 m, overlap 1.00) supports the match, but no nomination/photo
evidence verifies that this log form, roof, or openings are Emerson School's.

| Category | Score /5 |
|---|---|
| Massing | 3.0 |
| Openings | 2.0 |
| Features | 2.0 |
| Materials | 2.5 |
| Footprint | 4.5 |
| **Mean** | **2.8** |

Verdict: HELD

Pass bar (mean >= 3.5, no category < 3, footprint >= 3) is not met: openings,
features and materials are below 3 because they are invented, not evidenced.

## Largest discrepancy

The entire identity layer is conjectural: gable roof form/pitch, west gable-end
door, 3 south + 2 north + 1 east windows, chimney position/height, stoop and
foundation are a generic one-room-school pattern with no Section 7/photo source.
A plausible log box on the right footprint is not yet a verifiable model of
this school. Secondary: walls read as flat brown panels (clapboard texture in
the script) with exaggerated protruding log-end corner boxes and no horizontal
log courses, so even the one documented material — log — is not legible except
at the corners.

## Fixes

1. Obtain digitized nomination/photos (or dated substitute photographs) and
   re-sculpt roof form, door/window count and placement, and chimney from that
   evidence; until then keep HELD and label every inferred element.
2. Replace clapboard/flat wall treatment with horizontal log courses on all
   elevations and reduce corner log-ends to realistic alternating protrusion.
3. Verify eave/ridge heights and roof covering/colour against evidence;
   current 3.0/4.7 m and grey-brown roof are estimates.
4. Confirm door elevation and stoop from evidence rather than assuming a west
   gable-end entry.

## Re-judge (stage 5)

Independent critical re-judge, not the sculptor/fixer. Evidence remains the
cached not-digitized NPS placeholders (1,965 bytes each — no Section 7, no
photos), the stage-5 evidence-search note
(`100012057-evidence-note.md`: county/press text confirms one-room log
c.1909, operated 1914–1959, restored; image search returned unrelated Emerson
Schools; Mapillary within 500 m returned 0; no dated exterior photograph
obtained), README, `render.png`, and `sculpt.py`. Verified `candidate.gltf`
is byte-identical to `rounds/stage-5.gltf` (sha256
c16e2ef46bd7cb5a7bcdb6b342088050199dee776c2a1a40bd1042dcda24b788).

Identity flag: IDENTITY PLAUSIBLE / UNVERIFIED — sole footprint inside the
NRHP polygon (0.7 m, overlap 1.00) supports the match, anchor unverified, but
with no nomination or photograph there is still no evidence that this roof
form, door, window pattern, chimney, heights or roof covering are Emerson
School's. Missing nomination evidence is itself the material unresolved issue;
the model must not pass on plausible component appearance.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.0 | Footprint-locked one-room log box (8.6×7.0 m) is consistent with the documented building type, but the gable roof form/pitch and 3.0/4.7 m eave/ridge heights are inferred, not evidenced. |
| Openings | 2.0 | West gable-end door, 3 south + 2 north + 1 east windows remain a generic one-room-school pattern, explicitly INFERRED; no source verifies count, placement, size or door elevation. Regular and tidy, but invented. |
| Features | 2.0 | Chimney/stovepipe position and height, door stoop and foundation treatment are conjectural; no documented feature beyond "log" is modelled because none is known. |
| Materials | 2.5 | Log is the one documented material, yet in the render the walls still read as flat brown panels: the added horizontal course bands are same-colour and barely legible, corner log ends remain chunky protruding blocks, and the grey-brown roof covering is an estimate. The stage-5 code change does not yet read as log construction. |
| Footprint | 4.5 | Strongest element: sole candidate in the NRHP polygon, 0.7 m from the point, overlap 1.00, no competing footprint. Held below 5 only because the anchor is unverified and identity of the form above the footprint is unconfirmed. |
| Mean | 2.8 | |

Verdict: HELD

Pass-bar assessment: mean 2.8 < 3.5, and Openings (2.0), Features (2.0) and
Materials (2.5) are all below 3; only Footprint (4.5 >= 3) meets its
requirement. Pass bar (mean >=3.5, no category <3, footprint >=3) is not met.

## Largest remaining discrepancy

The entire identity layer remains conjectural: roof form/pitch, door
elevation, window count/placement, chimney, stoop, heights and roof covering
have no Section 7 or photographic source. A plausible log box on the right
footprint is still not a verifiable model of this school, and even the
documented log material is not legible in the render.

Improved/regressed vs stage 3 (mean 2.8, HELD): neither materially improved
nor regressed — mean unchanged at 2.8, every category score unchanged.
Per-prior-fix assessment: (1) obtain nomination/photos and re-sculpt from
evidence — searched this round (web, image search, Mapillary) with no dated
exterior photograph found; correctly still HELD with every inferred element
labelled, but the owed fix remains outstanding; (2) horizontal log courses
and reduced corner log-ends — implemented in code, but courses are
same-colour and illegible in the render and corner ends still protrude as
exaggerated blocks, so no Materials gain can be credited; (3) verify
heights/roof covering — unverified, still estimates; (4) confirm door
elevation/stoop — unconfirmed, still assumed west gable-end entry. The honest
INFERRED labelling in README, sculpt.py and the render title is good practice
and is credited in this assessment, but labelling does not raise scores.

Regression/detail check: no regression — windows remain regular, evenly
spaced and non-overlapping; no complexity was added without evidence, and no
silhouette detail (chimney, stoop) can be verified or falsified against
imagery that does not exist in cache. The one detail defect persisting from
stage 3 is the exaggerated corner log-end blocks relative to the wall plane.

Concrete next fixes (HELD):
1. Obtain the digitized nomination/photos when NPS publishes them (2025
   listing), or a dated substitute exterior photograph from the Sublette
   County Historic Preservation Board / Zembo Ranch, and re-sculpt roof form,
   door/window count and placement, chimney and heights from that evidence;
   keep HELD and INFERRED labels until then.
2. Make the documented log construction legible regardless: tonal contrast
   between horizontal courses (shadow gap / alternating tone) and corner
   log-ends reduced to realistic alternating protrusion flush-ish with the
   wall, verified in a re-render.
3. Verify the anchor against the footprint ring and record the verification,
   the one score-relevant item not blocked on missing evidence.
