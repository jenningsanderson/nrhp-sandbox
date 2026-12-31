---
nrhp_ref: 91001818
name: Scowcroft, Heber, House
state: utah
county: weber
city: Ogden
address: 795 24th St.
gers_id: ae181c34-932c-4dbe-af27-c20a2614d4fd
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.95969227
lat: 41.22148229
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001818.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001818.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001818
anchor:
  lon: -111.95969227
  lat: 41.22148229
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000002393420f6bfd5bc078865fa05a9c444075ea25216cfd5bc0b442eca75a9c4440810b0d1f6cfd5bc0d289a9995a9c4440fecd305a6cfd5bc0fb08579b5a9c4440c92d9c5a6cfd5bc03192e2885a9c4440a53d14bb6cfd5bc0efd0668b5a9c44406f9d7fbb6cfd5bc0ea6f534d5a9c4440b6bf0ef76cfd5bc013ef004f5a9c4440271c30fe6cfd5bc0e52e1dce579c444040f108136bfd5bc02cf587c1579c4440ab3132126bfd5bc0cd1a61f6579c4440beb6c8876afd5bc07a1c06f3579c4440beb6c8876afd5bc003d2fe07589c444076210cf269fd5bc06e122807589c4440d02456eb69fd5bc09ca4f9635a9c4440edf2ad0f6bfd5bc084622b685a9c44402393420f6bfd5bc078865fa05a9c4440
  bbox:
  - -111.95977783203125
  - 41.22142791748047
  - -111.95958709716797
  - 41.22152328491211
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001818 — Scowcroft, Heber, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

Heber Scowcroft House: 2-story foursquare Neoclassical brick, raised concrete basement ashlar-scored, nearly square plan central passage, bilateral front symmetry, shallow hipped tile roof wide eaves, central front dormer, full-width hipped-roof front porch on four square masonry columns Corinthian capitals, dentil + paired brackets, west projecting bay with deck/masonry railing, double-hung + tripartite casements stone sills/heads/jambs, belt course at upper sills, SE greenhouse/porch restored. Photo p.1: north front porch, hip roof, dormer, chimney.

## Match decision

Nearest 14.2 m score 25.8 (<34 assumptive), 139 m2/16x11 m 2 floors at SW corner 24th/Monroe converging nearly-square foursquare; identity_held.
Anchor = footprint ring vertex-mean (-111.95969227, 41.22148229),
never the NRHP point [-111.95947279699999, 41.22156208600006]. Footprint 140 m2,
Overture version 3, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None,
height 3.841616153717041, floors 2. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 9.8 m. Eave 7.0, hip ridge 9.8, chimney 10.8; Overture h3.84 ML rejected vs 2-story+basement.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

porch deck/roof extended, four square masonry columns enlarged with capitals/bases, porch railing and centre steps, larger central dormer, tripartite front windows, belt course, dentil brackets, west-bay windows/rail; east side windows regularised. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 91001818 Scowcroft, Heber, House (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Full-width porch columns/railing and central dormer absent; side elevations have wrong oversized window bands
footprintProblem: unsure-match
Fix instructions: Build porch on four masonry columns with railing/steps, central dormer, tripartite windows, belt course
Identity-held: score 25.8 assumptive; stays HELD.
Regression check: candidate = stage-3 (identical triangle count); stage1->2->3 added openings/features without removing massing. Window/bay regularity checked in az45/225 renders - no irregular overlapping openings beyond panelisation. Silhouette details checked against photo/Section 7 (see largest discrepancy).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Rendered rounds/stage-5.gltf
(candidate.gltf identical) at azimuths 0/45/135/225/315 plus stage-3 az45 for
regression, compared with cache-ut16 nomination photo and Section 7 text.
Painter artifacts distinguished from geometry: flat renderer ignores embedded
wall texture (cream walls), dark flat-roof planes dominate elevation projections,
and window quads show bowtie triangulation outlines; materials scored from
glTF palette (wall texture mean, roof/trim/accent factors). Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Identity-held stays HELD unless proven.

Re-judge scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven; hipped roof still steep/tall vs shallow tile hip and west bay/deck simplified
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Full-width porch on four masonry columns with railing/steps, central dormer, tripartite windows and belt course now present (az135), correcting oversized stage3 side bands. Wall texture 0.60/0.35/0.28 brick plausible. Regression: porch/dormer added (838->1546 tris), openings regularised; identity-held stays HELD.
