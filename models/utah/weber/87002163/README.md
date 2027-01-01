---
nrhp_ref: 87002163
name: Fern--Marylyn Apartments
state: utah
county: weber
city: Ogden
address: 2579 Adams Ave.
gers_id: 7bf3616f-d659-42d2-8d01-601bc4fb2c1f
overture_version: 2
status: held
lon: -111.96805507
lat: 41.218799
eave_height_m: 10.8
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002163
anchor:
  lon: -111.96805507
  lat: 41.218799
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000043209738f2fd5bc0665b17c8fd9b44400d69f926f2fd5bc0fd778e12059c4440b847252bf5fd5bc009b07e22059c4440be631d33f5fd5bc0f950fdde019c4440a0a3fa73f6fd5bc0350d8ae6019c4440cf3ea07df6fd5bc0ae4f94dffd9b444043209738f2fd5bc0665b17c8fd9b4440
  bbox:
  - -111.96817016601562
  - 41.21868133544922
  - -111.96790313720703
  - 41.218910217285156
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
---

# 87002163 — Fern--Marylyn Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

Fern/Marylyn: two joined 3-story brick flat-roof buildings; Fern (north, 1926) narrow end to Adams, centered entrance framed by full-height dark-brick pilasters + raised parapet, dark brick over windows, diamond brick sections above upper windows, light accents; Marylyn (south, 1923) horizontal, two vestibules in south facade, lower roofline, decorative metal canopies. Photo p.1: Adams front, Fern right taller, Marylyn left lower.

## Match decision

Point-in-footprint score 90, 466 m2 joined trace; accepted, modelled as two stepped volumes in one trace.
Anchor = footprint ring vertex-mean (-111.96805507, 41.218799),
never the NRHP point [-111.96813956999995, 41.218697261000045]. Footprint 470 m2,
Overture version 2, sources ['OpenStreetMap'], name None,
height None, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.8 m, total 12.3 m. 3 stories + raised basement eave 10.8, cornice 11.350000000000001, chimney 12.3; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

overlapping upper-front windows fixed by removing duplicate west rows; Fern north block raised (11.9 m + cap) with step band, centred entrance, full-height dark pilasters, canopy and diamond panels; Marylyn two south vestibules with metal canopies/doors/steps; cornice split at the step. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002163 Fern--Marylyn Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Two joined buildings' height step and diamond-brick/pilaster identity weak; overlapping windows at upper front
footprintProblem: none
Fix instructions: Sharpen Fern/Marylyn step, dark pilasters, diamond panels, canopies; fix overlapping openings

Regression check: candidate = stage-3 (identical triangle count); stage1->2->3 added openings/features without removing massing. Overlapping upper-front windows are a regularity regression to fix. Silhouette details checked against photo/Section 7 (see largest discrepancy).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Rendered rounds/stage-5.gltf
(candidate.gltf identical) at azimuths 0/45/135/225/315 plus stage-3 az45 for
regression, compared with cache-ut16 nomination photo and Section 7 text.
Painter artifacts distinguished from geometry: flat renderer ignores embedded
wall texture (cream walls), dark flat-roof planes dominate elevation projections,
and window quads show bowtie triangulation outlines; materials scored from
glTF palette (wall texture mean, roof/trim/accent factors). Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Identity-held stays HELD unless proven.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Diamond-brick panels and dark pilaster identity still weak; side/rear windows sparse
footprintProblem: none
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Fern/Marylyn height step, two entries with canopies and dark pilaster strip now present and overlapping upper windows fixed; decorative diamond panels barely read. Wall texture 0.69/0.50/0.39 light brick plausible, dark-brick contrast underplayed. Regression: step/entries added (2132->2714 tris), openings regularised vs stage3.
