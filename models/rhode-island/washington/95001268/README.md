---
nrhp_ref: '95001268'
name: Black Farm
state: rhode-island
county: Washington
city: Hopkinton
address: Bounded by the Rockville--Alton Rd. (RI 112) and the Wood R.
gers_id: 0a9cfa20-e524-47da-9cf7-23c27dfb27e4
overture_version: 2
status: held
lon: -71.72110637
lat: 41.47116948
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001268
sculpt: sculpt.py
anchor:
  lon: -71.72110637
  lat: 41.47116948
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000002163a4cd27ee51c0e2557b7d52bc444021bc2cdc28ee51c0efad484c50bc4440ab1b391c27ee51c0e41f6c674ebc44403960579327ee51c0615bf56f4dbc44405dc6a8c626ee51c0e5c97f924cbc444004221f4f26ee51c0fc4dcd8a4dbc444070f2b62d25ee51c08c6a11514cbc4440b288bc4024ee51c0d2b47a3d4ebc44402e008dd225ee51c0669c2bef4fbc44400b41b39025ee51c02a98e77750bc4440f8cf89f326ee51c0dc9843f751bc4440da9fd51327ee51c0ee79feb451bc44402163a4cd27ee51c0e2557b7d52bc4440
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e574a858-5cda-444c-962a-e0957080cb66
  judge_agent: 4bcad61a-8d04-457d-971c-bb39acd60337
  fix_agent: a7c96eb1-2558-4359-a943-8a0cdbe35fdd
  rejudge_agent: 9f09f331-2634-4496-96ec-9aabfb5bd689
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 95001268 — Black Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered `render.png` with `pipeline/render_gltf_png.py` and compared with
the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed. Held, ships with quality noted.**

## Evidence (nomination Section 7 read; photos viewed)

- Late-18th-century 1.5-story wood-frame centre-chimney gambrel-roof dwelling, 5 bays wide x 2 deep, centre south entrance with 3 granite steps, bulkhead SW corner, clapboard south / wood shingles other sides, asphalt roof, plain cornice, modern sash in early plank frames.
- Early/mid-19th-century 2.5-story ell north, c.1950 1-story ell east of it, exterior brick chimney west. Farm complex (corn crib, barns, guest cottage, cemetery) not modelled; house only. Photos ph-01 overview looking east, ph-03 house looking northeast viewed.

## Match decision

Complex in NRHP polygon: 4 stored candidates score30 polygon-overlap. Chosen southernmost 0a9cfa20 area226.5m2 (house south of outbuildings per text/photo overview); a0bac2f7/b053365d/146b5226 north/east are barns/outbuildings, rejected for house model. Footprint merged house+ells, identity assumptive, held.
Chosen GERS 0a9cfa20-e524-47da-9cf7-23c27dfb27e4 (Overture version 2, footprint area
229.4m2, Overture height 4.615877151489258). Anchor = footprint ring
vertex-mean (-71.72110637, 41.47116948), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 4.2m /
   total 7.4m from documented stories/form and photos.
Gaps/inference: unseen elevations follow the documented rhythm; fine
ornament is bands/blocks; lettering is plain bands, not modelled text.

## Stage-5 fix round (2026-12-31, neither sculptor nor judge)

true gambrel re-profile (steep lower/shallow upper slope, gambrel gable ends) at 1.5 stories, north ell lowered to secondary, five-bay south facade with centre door/granite steps/SW bulkhead, upper sash as slope dormers, centre+west chimneys, red frames/base removed, clapboard off-white base colour. House-only scope of farm complex noted.
Common: long walls/openings panelized and offset proud (triangular
shards were painter-sorted single quads), explicit documented wall
baseColorFactor via stage-5 texture. `rounds/stage-5.gltf` = candidate
(hash-verified), `render.png` faces principal facade, compared with
nomination photo. Status held, publishable false, no scores; JUDGE.md
unedited. FOOTPRINTS/GERS/anchor unchanged.

## Stage-7 fix round (2026-12-31, neither sculptor, judge, nor stage-5 fixer)

four invented south dormers removed -- plain gambrel slope as in ph-03, five-bay south facade and centre door kept, west gambrel attic window added; north ell subordinated (narrowed/shortened, eave 5.7->4.9m, ridge 7.9->6.6m below the 7.4m gambrel ridge) and east ell lowered, ell windows/band refitted; SW bulkhead given its gable roof. House-only/assumptive footprint remains, so held.
Common: glazing/opening planes subdivided into <=0.28m cells and offset further proud, wall panelization finer (0.6m), roof/box planes segmented, so painter-sorted renders no longer interleave wall panels through panes as shattered triangular shards; plain dark glazing and stage-5 colours kept. Verified: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Stage-9 fix round (2026-12-31, neither sculptor, judge, nor stage-5/7 fixer)

east ell finished: plain sash windows on east/south/north faces (ell form documented Section 7, fenestration placement inferred and labelled as such -- no photo shows it), corner boards, trimmed segmented shed roof with south fascia replacing overhang flap -- no longer a blank box; material differentiation as geometry: fine clapboard course lines on south face only vs coarser shingle butt courses on north/east ells (Section 7: clapboard south, shingles other sides); plain cornice strengthened with gable-end returns. Plain gambrel slope (no dormers), five-bay south facade and subordinated ells confirmed at stage-7 kept. House-only scope/assumptive footprint remains, so held.
Verified: `rm candidate.gltf && uv run python sculpt.py` exit 0 from the building folder; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Judge reviews

# JUDGE — 95001268 Black Farm (independent critical judge, tranche W7)

Final scores: 2.5/2.5/2.5/2/2.5 = 2.4
Verdict: HELD
Largest discrepancy: The 1.5-story centre-chimney gambrel house does not read — it renders as a steep gabled block dominated by a taller ell, with the five-bay south facade absent.
footprintProblem: one-of-several

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores in 0.5 steps, 1-5 (massing/openings/features/materials/footprint).
Evidence: README match decision/identity flags, nomination Section 7 text and main photo(s) in cache-washington-7, and render.png viewed. Identity is provisional/assumptive where the README says so; verdict follows the score bar.

## Justification
- **Massing:** 2.5 — House + north ell + small east ell are present, but Section 7/photos ph-01 overview and ph-03 house show a low 1.5-story gambrel dwelling (5 bays x 2) with a 2.5-story north ell; render's main roof is a steep plain gable/hip and the ell towers over it.
- **Openings:** 2.5 — Centre south entrance with 3 granite steps, five-bay front, modern sash in plank frames, bulkhead at SW corner. Render shows red-framed windows on side/ell walls and steps at the edge; five-bay rhythm and centre door do not read.
- **Features:** 2.5 — Centre and exterior west brick chimneys and bulkhead/steps are hinted; gambrel profile, plain cornice and granite steps are not legible, chimney sits oddly through the roof slope.
- **Materials:** 2 — Clapboard south / wood shingles other sides with asphalt roof renders uniform tan with undocumented red window frames and red base band.
- **Footprint:** 2.5 — README: house only of a farm complex (corn crib, barns, guest cottage, cemetery not modelled), assumptive southernmost candidate, merged house+ells footprint 229.4 m2.

## Regression / detail pass
Gambrel-to-gable is the key silhouette error. Red trim over-complicates colour while the regular five-bay facade is under-modelled; ell dominance inverts the documented hierarchy.

## Concrete fixes
1. Re-profile the main roof as a true gambrel (steep lower slope, shallow upper) at 1.5 stories and lower the north ell's visual dominance to its documented slightly-taller-but-secondary role.
2. Build the five-bay south facade with centre door, 3 granite steps, sash in plank frames and SW bulkhead; remove red frames/base.
3. Centre the main chimney on the ridge and place the exterior brick chimney on the west gable end as documented.
4. Differentiate clapboard (south) from shingles (other sides) by tone/texture; note house-only scope of the complex in the package.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3/3/2.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Four invented south dormers puncture the gambrel slope, which photo ph-03 shows plain, and the north ell still dominates the 1.5-story house.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: true gambrel profile (steep lower/shallow upper) at 1.5 stories with north/east ells now reads against Section 7/photos ph-01/ph-03, though ell bulk remains secondary only by a small margin. Openings 3: five-bay south facade with centre door/granite steps and SW bulkhead landed, but upper sash as four slope dormers is undocumented and panes are shattered. Features 3: centre and west exterior chimneys, steps and bulkhead present; plain cornice weak. Materials 2.5: off-white clapboard tone and red trim removed, but clapboard-vs-shingle differentiation absent. Footprint 2.5: house-only scope of the farm complex, assumptive southernmost merged house+ells footprint. Regression vs stage-3: gambrel/5-bay fixed, dormers are a new detail error.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/2.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: House-only scope of the farm complex on an assumptive merged house+ells footprint still caps the model.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-7.gltf. Massing 3.5: 1.5-story centre-chimney gambrel house with plain south slope and subordinated north/east ells now matches Section 7/photos ph-01/ph-03 hierarchy; east ell remains a blank flat-roofed box. Openings 3.5: five-bay south facade with centre door, granite steps and coherent sash reads; the four invented south dormers are removed and glazing shards are gone. Features 3.5: centre/west chimneys, steps and gabled SW bulkhead present; plain cornice weak. Materials 2.5: off-white clapboard tone correct, clapboard-vs-shingle differentiation absent. Footprint 2.5: assumptive southernmost merged footprint, barns/corn crib/guest cottage/cemetery not modelled. Regression vs stage-5: invented dormers and ell dominance fixed, no new silhouette error beyond the east-ell box.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.2
Verdict: HELD
Largest discrepancy: House-only scope of the farm complex on an assumptive merged house+ells footprint still caps the model.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-9.gltf (e685ebc6). Own renders az0 (south)/az90 (east ell)/az180/270 vs photos ph-01/ph-03/Section 7. Massing 3.5: 1.5-story centre-chimney gambrel house, plain south slope, subordinated north/east ells; east ell no longer a blank flat-roofed box. Openings 3.5: five-bay south facade, centre door, granite steps, coherent sash, no invented dormers; east-ell sash on east/south/north faces is inferred placement, labelled as such in README (no photo shows it) — acceptable, plain and regular. Features 3.5: centre/west chimneys, steps, gabled SW bulkhead, corner boards, trimmed segmented shed roof with fascia, strengthened cornice with returns. Materials 3: off-white tone explicit, fine clapboard course lines south only vs coarser shingle butt courses on ells per Section 7; differentiation is subtle/dashed at render scale. Footprint 2.5: assumptive southernmost merged footprint, barns/corn crib/guest cottage/cemetery not modelled — scope/footprint cap, not model. Regression vs stage-7: blank east ell and absent material differentiation fixed; plain gambrel and five-bay rhythm preserved, no shard glazing.
