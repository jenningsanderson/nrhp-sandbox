---
nrhp_ref: '79000009'
name: Henry Marchant Farm
state: rhode-island
county: Washington
city: South Kingstown
address: S. County Trail
gers_id: c32ab757-3941-4241-9cfb-ff9af925553f
overture_version: 4
status: held
lon: -71.59770833333333
lat: 41.48128966666667
eave_height_m: 5.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000009
sculpt: sculpt.py
anchor:
  lon: -71.59770833333333
  lat: 41.48128966666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004a44f81741e651c05d33f9669bbd44404a44f81741e651c0a08a1bb798bd4440742502d53fe651c0a08a1bb798bd4440742502d53fe651c0aa9cf6949cbd444038bf61a241e651c0aa9cf6949cbd444038bf61a241e651c05d33f9669bbd44404a44f81741e651c05d33f9669bbd4440
  bbox:
  - -71.597756
  - 41.481223
  - -71.597646
  - 41.481341
publishable: false
held_reason: assumptive/one-of-several match score 30.0 polygon-overlap, dist 65.4m
  from parcel centroid; identity provisional
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: assumptive/one-of-several match score 30.0 polygon-overlap, dist 65.4m
    from parcel centroid; identity provisional
  sculptor_agent: bcb80fba-9075-420f-9860-e376799e1258
  judge_agent: 15d7447e-98d9-4940-a156-b246223490c4
  fix_agent: 3b84f660-09b7-4806-8692-ae5a97b47588
  rejudge_agent: 9ae090f3-5d1d-473a-b2cb-2e0f81d61dd7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000009 — Henry Marchant Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-79000009.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

Materials note: NPS pdfhost Text/79000009.pdf retrieved 2026-12-30 is misfiled (St. James Episcopal Church, 833 W. Wisconsin Avenue — not this property); Section 7 read from RIHPHC copy http://preservation.ri.gov/sites/g/files/xkgbur406/files/pdfs_zips_downloads/national_pdfs/south_kingstown/soki_south-county-trail-3401_henry-marchant-farm.pdf cached as 79000009-RIHPHC.pdf. NPS Photos PDF is correct for this ref.

## Evidence (nomination Section 7 read; photos viewed)

- Henry Marchant House (RIHPHC nomination copy; NPS pdfhost Text for 79000009 is a different property, St. James Episcopal, Wisconsin — Photos PDF is correct): two-and-a-half-storey gable-roof centre-chimney timber-frame clapboard five-bay five-room house, shallow one-storey lean-to across rear, traditionally 1750-60, details suggest 1720-40 (photo fig.2 facade from southeast).
- Chief ornament centre entrance: Doric pilasters, cushion-frieze entablature, large pediment overlapping sill of window above (fig.3). First-storey facade/side windows splayed lintels; second-storey front/rear abut eaves, cornice mitered around frames; original 8/12 sash.
- Cellar only beneath front parlours, stone steps + bulkhead; attic smoking chamber east of chimney. Farm sits well back from South County Trail on ninety acres.

## Match decision

Chosen candidate 0 (c32ab757) score 30.0 polygon-overlap 1.00 dist 65.4m from parcel centroid area 93.5m2, sole candidate in polygon: main block 6.4x13.0m (five-bay east facade) + west lean-to strip on north portion. Next buildings 174m+ east. Identity assumptive/one-of-several, held. Mapillary 300m: 0 panoramas, none used.
Chosen GERS c32ab757-3941-4241-9cfb-ff9af925553f (Overture 2026-12-16.0 version 4, area 93.5m2).
Anchor = footprint ring vertex-mean (-71.59770833333333, 41.48128966666667), never the NRHP point [-71.59852587493387, 41.48114970135259].

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.6m /
   total 9.0m from documented storeys/form and photos
   (Overture height: None).
Gaps/inference: Lean-to footprint covers north portion of rear only (modelled as found, not extended); farm outbuildings/cemetery not modelled. Unseen elevations follow the documented
rhythm; fine ornament is bands/blocks; lettering/signage is plain bands,
not modelled text.

Stage-5 (judge fixes): five equal bays both storeys, upper windows abutting eaves under cornice; large entrance pediment overlapping sill above with Doric pilasters/cushion-frieze entablature; chimney enlarged/centred; lean-to modelled across full rear (footprint strip covered north portion only, extended per Section 7); white clapboard; stray facade diamond removed via panelized walls. Explicit colours.

Stage-7 (re-judge fixes): entrance pediment enlarged to 3.8 m wide with apex 4.55 m, overlapping the 3.7 m sill of the window above (Section 7/fig.3, RIHPHC copy), wider Doric pilasters, cushion-frieze blocks and bed mould, tympanum shadow line for legibility; upper sash tops raised to 5.58 m abutting the eaves, facade sash widened/proud, splayed lintels enlarged; chimney enlarged to 2.0 m with solid cap. No fix rejected; identity assumptive/one-of-several, so held. Footprint/GERS/anchor unchanged; panelized walls, opening offsets and explicit base colours from stage-5 kept. Verified: `uv run python sculpt.py` exit 0, `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match), `render.png` re-rendered facing the principal facade and viewed against the nomination photo(s). Status held, publishable false, no scores claimed; JUDGE.md unchanged.

Stage-9 (final fix iteration, stage-7 re-judge): centre chimney rebuilt as a large solid segmented stack (2.0 m wide, segmented masonry, trim corbel band, solid cap slab with pale cap top) raised clear of the 8.7 m ridge to 9.98 m per the facade photo (total_height_m updated 9.0 -> 10.0) -- no hollow diamond cap hidden behind the roof. No fix rejected; identity assumptive/one-of-several, so held. Footprint/GERS/anchor unchanged; panelized walls, opening offsets and explicit base colours kept. Verified: `uv run python sculpt.py` exit 0, `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match), `render.png` re-rendered facing the principal facade and viewed against the nomination photo(s). Status held, publishable false, no scores claimed; JUDGE.md unchanged.

## Judge reviews

# JUDGE — 79000009 Henry Marchant Farm

Final scores: 3.5/2.5/3/3/3 = 3
Verdict: HELD
Largest discrepancy: Only two window bays plus the door appear on the facade, leaving the right half blank where the documented five-bay front should continue.
footprintProblem: one-of-several

Scores are massing/openings/features/materials/footprint, judged independently against nomination Section 7 text and photos in cache-washington-4 and the sculptor render (render-79000009.png); no render.png was in the building dir. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3.5: 2.5-storey gable-roof main block is plausible, but the shallow rear lean-to (modelled only on the north portion) does not read and the centre chimney is small/offset versus the large stack in photo fig.2. Identity is assumptive/one-of-several per README (sole candidate, 65.4 m from parcel centroid); NPS Text PDF is misfiled, so Section 7 was read from the RIHPHC copy (79000009-ri.txt).
- Openings 2.5: five-bay facade with centre entrance is documented; render shows two bays left of the door and a blank wall right of it. Second-storey windows should abut the eaves with cornice mitered around frames.
- Features 3: entrance pilasters/entablature and steps are token-present, but the large pediment overlapping the sill of the window above — the chief ornament — is absent.
- Materials 3: beige walls and brown sash versus white clapboard in fig.2; splayed lintels not shown.
- Footprint 3: main block plus partial lean-to strip only; farm outbuildings/cemetery (five contributing resources) are not modelled, hence one-of-several.

## Regression / detail pass

Regular five-bay rhythm truncated to three bays — a silhouette/facade error, not over-complication. A stray pale diamond shape on the facade adds noise.

## Concrete fixes

1. Restore five equal bays across the facade: centre door, two 8/12 windows each side on both storeys, upper windows abutting the eaves.
2. Add the large entrance pediment overlapping the sill of the window above, with Doric pilasters and cushion-frieze entablature.
3. Enlarge/centre the chimney stack and model the lean-to across the full rear.
4. Whiten clapboard walls; remove the stray facade diamond.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3/3.5/3 = 3.3
Verdict: HELD
Largest discrepancy: The entrance pediment is a small hood that does not overlap the sill of the window above as documented.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: 2.5-storey gable main block, centred chimney and full-rear lean-to now read, improving on stage-3, though the chimney is small/hollow-topped versus the large stack in fig.2/3; identity remains assumptive/one-of-several (sole candidate 65.4 m from parcel centroid, NPS Text misfiled, Section 7 from RIHPHC copy 79000009-ri.txt). Openings 3.5: five equal bays on both storeys restored with centre door, but upper windows do not abut the eaves and sash render narrow/X-shaped. Features 3: Doric pilasters/entablature token-present, but the chief ornament — large pediment overlapping the sill above — is undersized; stray facade diamond removed. Materials 3.5: white clapboard matches fig.3, splayed lintels weak. Footprint 3: main block plus lean-to only, farm outbuildings/cemetery unmodelled, hence one-of-several. Held on mean. Candidate.gltf hash-matches rounds/stage-5.gltf (verified sha256).

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: The enlarged chimney still reads as a hollow diamond-framed cap largely hidden behind the roof rather than the large solid centre stack in the facade photo.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: 2.5-storey gable main block and rear lean-to match the RIHPHC Section 7 (79000009-ri.txt) and facade photo, though roof/chimney proportions remain imperfect and identity is assumptive. Openings 3.5: five equal bays on both storeys with upper sash raised to the eaves and widened facade sash, though panes still render narrow/X-shaped. Features 3.5: the enlarged entrance pediment now overlaps the sill of the window above with pilasters, cushion-frieze blocks and steps legible, fixing the stage-5 small hood. Materials 3.5: white clapboard and dark roof match the photo; splayed lintels remain weak. Footprint 3: main block plus lean-to only, with farm outbuildings/cemetery unmodelled and assumptive identity, hence one-of-several. No regression from stage-5; held on mean. Candidate.gltf hash-matches rounds/stage-7.gltf (verified sha256).

## Independent re-judge — stage-9
Re-judge scores: 4/3.5/3.5/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: The facade sash still render as narrow dark X-marked openings rather than the original 8/12 sash with splayed lintels in the RIHPHC Section 7 and facade photo.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 4: two-and-a-half-storey gable-roof main block, rear lean-to and five-bay facade match the RIHPHC Section 7 (79000009-ri.txt; NPS Text PDF misfiled) and facade photo, and the centre chimney is now a large solid segmented stack with corbel band and cap slab raised clear of the ridge, fixing the stage-7 hollow diamond cap hidden behind the roof, though the pale cap top still reads tray-like and the roof is steep; identity remains assumptive. Openings 3.5: five equal bays on both storeys with centre door and upper sash abutting the eaves, but panes remain narrow/X-shaped. Features 3.5: large entrance pediment overlapping the sill of the window above, with pilasters, cushion-frieze blocks and steps, remains legible. Materials 3.5: white clapboard and dark roof match the photo; splayed lintels remain weak. Footprint 3: main block plus lean-to only, with farm outbuildings/cemetery unmodelled and assumptive identity, hence one-of-several. No regression from stage-7 apart from the intended chimney height increase; passes the bar exactly. Candidate.gltf hash-matches rounds/stage-9.gltf (verified sha256).
