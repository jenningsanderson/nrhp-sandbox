---
nrhp_ref: 80003985
name: Murdoch, John, House
state: utah
county: wasatch
city: Heber City
address: 261 N. 400 West
gers_id: 5340bf3b-4850-4e8b-a1c5-88fbd0287c34
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.420749625
lat: 40.511207275000004
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003985.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003985.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003985
anchor:
  lon: -111.420749625
  lat: 40.511207275000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e6b6d848edda5bc0976f7d586f414440aa115553edda5bc0071feffa71414440688c20dfefda5bc02b6b9be2714144409710bdd6efda5bc01a7cabbf6f4144405de73ae8edda5bc0e5f21fd26f414440864fdfd7edda5bc0dbb232d06b4144403a03232febda5bc0b76686e86b4144401cbc653debda5bc062e6f16a6f414440e6b6d848edda5bc0976f7d586f414440
  bbox:
  - -111.4208906
  - 40.5111027
  - -111.4206045
  - 40.5112909
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003985 — Murdoch, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1880 John Murdoch House: 1.5-story frame/adobe asymmetrical cross-plan, steep cross gables, symmetrical main facade, hipped-roof front porch with turned supports, fieldstone foundation, pine siding scored vertically to imitate stone, wide moulded cornice with gable returns, pedimental headers over 2/2 windows, oval-light front door, rear hipped porch wrapping back. Photos p.1 viewed (front looking east to west, picket fence). Section 7 read.

## Match decision

Point-in-footprint top candidate score 90.0, 263 m2, margin 65.6. Confident (trace includes porches/additions).
Anchor = footprint ring vertex-mean (-111.420749625, 40.511207275000004),
never the NRHP point [-111.42075958599997, 40.511139858000035]. Footprint 262.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.8 m. Eave 5.2/ridge 8.8 m steep cross-gable 1.5 story; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Expanded house from 2 m inset to near trace edges (porch/addition at trace extents), turned porch supports with capitals, oval-light door, pedimental headers, cornice returns. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 80003985 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Cross gables, front porch and picket fence read, but 2 m inset on all sides shrinks house within porch-inclusive trace and turned supports/oval-light door/cornice returns are weak.
footprintProblem: none

Fix instructions: Use trace edges for porch/addition extents, enlarge front gable/porch, turned supports, pedimental headers and oval-light door.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Cross gables read but front porch is small at side, roof is oversize, and picket fence posts dangle below deck edge vs photo.
footprintProblem: none
Regression check: Floating/dangling fence-post regression; windows regular; roof overlaps cross gable; silhouette roof-heavy.
Justification: Clapboard palette plausible and footprint confident, but mean below bar.
