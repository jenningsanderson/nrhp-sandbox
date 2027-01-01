---
nrhp_ref: 94001209
name: Howard Hotel
state: utah
county: box_elder
city: Brigham City
address: 35 S. Main St.
gers_id: b2ae9c6a-a88f-4091-9218-5113c447df9a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0154544
lat: 41.50964808571428
eave_height_m: 11.8
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001209
anchor:
  lon: -112.0154544
  lat: 41.50964808571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000008326d3b2ff005cc0f809568b3ec144402a2389b9ff005cc0ee3f321d3ac14440aef36f97fd005cc0b383a5153ac1444092cf2b9efa005cc0b988940b3ac144409ef0129cfa005cc09ab1683a3bc14440ebd27597fa005cc057128f7a3ec1444012b3a899ff005cc0f809568b3ec144408326d3b2ff005cc0f809568b3ec14440
  bbox:
  - -112.0156082
  - 41.5095839
  - -112.0152949
  - 41.5097212
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001209 — Howard Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Howard Hotel c.1903/1914: three-story Neoclassical Revival commercial block, west Main St front red brick, side walls adobe below/brick third story, pressed-metal cornice with brackets, large sash windows upper levels, central brick arch second level, first-floor plate glass + transoms, 1931 long vertical HOTEL sign perpendicular at third level (lettering not modelled). Photo p.1 viewed (NW corner).

## Match decision

Point-in-footprint, score 90, 389 m2, margin 54.8; accepted.
Anchor = footprint ring vertex-mean (-112.0154544, 41.50964808571428),
never the NRHP point [-112.01548128799999, 41.50967725100003]. Footprint 388.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.8 m, total 12.6 m. Cornice 11.8, total 12.6 m from photo (three stories); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Bracketed pressed-metal cornice (west+north brackets, stronger band); central second-level brick arch enlarged with arch-head brickwork; regular large sash on both upper levels; plate glass with transoms at ground floor; perpendicular vertical sign enlarged/raised at third level (TOTAL 13.4, no lettering); adobe/brick side-wall split band.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 94001209

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 4.0 (mean 2.90)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Three-story block reads, but pressed-metal bracketed cornice, central second-level brick arch, large upper sash rhythm, plate-glass/transom ground floor and vertical HOTEL sign are weak/absent.

Fixes (next round, stage 5+): Bracketed pressed-metal cornice; central arch; regular large sash upper levels; plate glass + transoms; perpendicular vertical sign at third level (no lettering); adobe/brick side-wall split.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Central arch/sign/sash rhythm read (rot1/rot2) but bracketed pressed-metal cornice weak; hip roof slab dominates.
footprintProblem: none

Justification: Adobe/brick side split and plate glass landed; sign blade thin but present. Close, below bar.
