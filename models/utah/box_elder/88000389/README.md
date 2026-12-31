---
nrhp_ref: 88000389
name: Brigham City Fire Station/City Hall
state: utah
county: box_elder
city: Brigham City
address: 6 N. Main St.
gers_id: 2101efa0-60e5-4d90-954a-fabb5e975939
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01536477142858
lat: 41.510664500000004
eave_height_m: 7.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000389
anchor:
  lon: -112.01536477142858
  lat: 41.510664500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000009ccafd69fe005cc023765c435fc144406c466172fe005cc0d75a4ef85bc1444096cb46e7fc005cc0721f14ef5bc144403ea3be76fa005cc02426a8e15bc14440f7c54a71fa005cc023d8b8fe5dc14440b61e74bff9005cc03b1a87fa5dc144402d8084bcf9005cc0888384285fc144409ccafd69fe005cc023765c435fc14440
  bbox:
  - -112.0155302
  - 41.5106165
  - -112.0152427
  - 41.5107197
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

# 88000389 — Brigham City Fire Station/City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1909/1935 Brigham City Fire Station/City Hall: rectangular two-story brick, hip roof, Spanish Colonial Revival; symmetrical west facade central projecting pavilion with curvilinear gabled parapet, paired double-hung windows either side second story, squared first-story openings (1935), red brick with white corner blocks/cast concrete trim, small one-story rear addition flat roof stepped parapet round-arched openings, north side five windows each story, south seven above. Historic photo p.1 viewed (1910 west side, bell tower since removed - not modelled).

## Match decision

Point-in-footprint named 'Municipal Building', score 90, 239 m2, margin 60.6; accepted.
Anchor = footprint ring vertex-mean (-112.01536477142858, 41.510664500000004),
never the NRHP point [-112.01537695599995, 41.51066895800005]. Footprint 239.3 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Municipal Building. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 9.6 m. Eave 7.4/hip ridge 9.6 m from photo proportion (two stories); Overture height 3.20 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Built projecting west pavilion with stepped curvilinear gabled parapet and crest (Spanish Colonial Revival signature); paired second-story windows either side, squared first-story openings; white corner blocks and cast-trim band strengthened; south first-story window rhythm completed (north five/south seven above retained); roof colour muted so it no longer dominates.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 88000389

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

Largest discrepancy: Hip-roof two-story block reads, but central pavilion with curvilinear gabled parapet — the Spanish Colonial Revival signature — is missing/unreadable; openings very sparse, roof colour dominates.

Fixes (next round, stage 5+): Build projecting pavilion + curvilinear parapet; paired second-story windows, squared first-story openings; white corner blocks/cast trim; north/south window counts per text.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: West pavilion parapet is stepped/crude rather than curvilinear Spanish Colonial Revival; hip roof dominates, openings still sparse.
footprintProblem: none

Justification: Pavilion, paired upper windows, white corner blocks verified rot1/rot2 (west hidden in SE); no regression. Close, below bar.
