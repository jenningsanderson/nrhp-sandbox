---
nrhp_ref: '73000010'
name: Palmer--Northrup House
state: rhode-island
county: Washington
city: North Kingstown
address: 7919 Post Rd.
gers_id: 754c92ba-64b1-4c1e-8211-948ba44fa6e1
overture_version: 2
status: held
lon: -71.46091421
lat: 41.57710702
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000010
sculpt: sculpt.py
anchor:
  lon: -71.46091421
  lat: 41.57710702
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000309ba50980dd51c059784dfeddc944400c0adeeb7fdd51c035fe8ef2ddc94440e8d43a1680dd51c0bf71080bddc944405401f73c7fdd51c01e1e1db2dcc94440429605137fdd51c095aaa399ddc9444066fc56467edd51c006949746ddc9444066440eb67ddd51c02e07d561e0c944406b6b9fe980dd51c092e0b2afe1c94440e228d42e81dd51c00a5f0432e0c94440a7a091be7fdd51c0f969dc9bdfc94440309ba50980dd51c059784dfeddc94440
  bbox:
  - -71.4610097
  - 41.5770476
  - -71.4607978
  - 41.5771999
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
review_status: sculptor only - awaiting independent judge; no score claimed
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
  sculptor_agent: 657db26d-d1c2-4e99-81c7-1f9e3141e4a5
  judge_agent: c70a1f7a-0aba-4428-a1e6-4773c57f6d10
  fix_agent: c618abfd-001a-4175-808d-a4c2b98c8a32
  rejudge_agent: 385ebb82-2cbb-4d0c-8b05-94e16685e6b8
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000010 — Palmer--Northrup House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Old part c.1640s 1.5-storey gabled house about 24x17ft; before 1740/45 expanded south-east, raised to two full stories, new gabled roof, house about 33x24ft; original stone chimney heightened in brick, second brick chimney in new part - two chimneys of clearly different ages.
- Four completely different facades, none symmetrical; windows replaced/restored varying 12-over-12, 9-over-9 to 6-over-6; batten doors. Photo p.1 (east looking west, small ell at left): shingled long facade with irregular sash, white clapboard gable end, tall stone chimney and shorter brick chimney, low ell/carport at left.

## Match decision

Chosen nearest 754c92ba score 30.8 dist 9.2m area 152.7m2, nearest <=25m on Post Rd frontage, flagged assumptive; footprint larger than documented 33x24ft (73m2) core, so ell/addition mass is included and flagged too-big/merged. All other candidates 147m+ away, rejected.
Chosen GERS 754c92ba-64b1-4c1e-8211-948ba44fa6e1 (Overture version 2, score 30.8,
dist 9.2m, area 152.7m2). Anchor = footprint ring vertex-mean
(-71.46091421, 41.57710702), never the NRHP point (-71.46072068999996, 41.577051649000055).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m/ridge 8.2m, chimneys 9.0m from two-storey form and east photo; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text. No
Mapillary imagery used, so no Mapillary attribution applies.

## Stage-5 fix round (2026-12-31)

Main block reduced to documented c.33x24 ft core (10.0x7.3 m); ell made low/subordinate with arched carport openings south and west; chimney materials swapped to photo (tall pale stone west, shorter dark brick east); fenestration de-regularised per facade and door placed on east gable end as photographed, white clapboard gable slab segmented with openings proud of it.
Wall material carries explicit base colour; long walls/roofs segmented and openings offset proud to avoid bowtie clipping. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Stage-7 fix round (2026-12-31)

Shingled long (south) facade corrected from three window bays to the photographed two bays up and two down, ground sash shortened to photo scale; both chimney cap slabs shrunk/thinned; ell carport arches reduced toward photo proportions. Assumptive-match / too-big footprint flag unchanged.
Stage-5 colours/panelization/opening offsets, FOOTPRINTS/GERS/anchor unchanged. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Judge reviews

# 73000010 — Palmer--Northrup House — Independent Judge

Final scores: 3/3/3/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: The 13.0x9.6 m main block is far larger than the documented c.33x24 ft (10x7.3 m) house, so the whole model reads overscaled.
footprintProblem: too-big

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores are massing/openings/features/materials/footprint, 0.5 steps, 1-5. Independent judge; sculpt.py/README.md not edited. Evidence: README match decision, nomination Section 7 text and main photo(s) in cache-washington-3, render.png.

## Justification

- Massing 3: two-storey gabled block plus low ell matches photo p.1 in type, but main block and ell together fill the 152.7 m2 footprint versus ~73 m2 documented core.
- Openings 3: sash rhythm present, but facades are regularised where text stresses four completely different, none symmetrical, with varying 12/9/6-over sash; gable-end door/window arrangement in photo not reproduced on the visible end.
- Features 3: two chimneys of different heights/materials attempted, but tall stone chimney is dark accent and shorter chimney pale wall colour — reversed against photo (tall pale stone, shorter dark brick); ell/carport arch absent.
- Materials 3: shingled long facade and pale clapboard gable-end slab capture photo contrast, but end slab is flat trim colour and roof/walls otherwise uniform.
- Footprint 2.5: ASSUMPTIVE nearest match (9.2 m, Post Rd frontage); footprint includes ell/additions beyond documented core, hence too-big.

## Regression / detail pass

Regularisation error: documented irregular fenestration made into a tidy grid. Chimney material/height contrast is present but colour-reversed; no spire/statue-type error.

## Concrete fixes

1. Reduce main block toward 10x7.3 m core within footprint and make ell clearly subordinate/carport-like with arched opening.
2. Swap chimney materials: tall pale stone, shorter dark brick; position per photo.
3. Break window grid to match photo asymmetry and place door on gable end as photographed.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The footprint (152.7 m2, assumptive match) still includes ell/addition mass well beyond the documented c.33x24 ft core, and the long facade has three window bays where the photo shows two.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5 — the main block is reduced to the documented c.33x24 ft (10.0x7.3 m) two-storey gabled core with a low subordinate ell, fixing the stage-3 overscale, though the ell's arched carport opening is oversized relative to the photo. Openings 3 — fenestration is less regularised and the door is now on the east gable end as photographed, but the shingled long facade shows three bays up and down against two-and-two in photo p.1, ground-floor sash are too tall, and the gable-end window/door arrangement only approximates the photo, so the four-different-facades irregularity of Section 7 is still not captured. Features 3.5 — chimney materials are correctly swapped (tall pale stone west, shorter dark brick east, per photo and the two-ages-of-chimney text), but both caps are oversized slabs. Materials 3.5 — shingled long facade against white clapboard gable end captures the photo contrast; roof and trim remain uniform. Footprint 2.5 — assumptive nearest match on Post Rd frontage including ell/additions beyond the documented core, hence too-big; no regression versus stage-3, but identity/scale of the footprint keeps it held.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The assumptive 152.7 m2 footprint still includes ell/addition mass well beyond the documented c.33x24 ft core.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5 — two-storey gabled core at documented scale with a low subordinate ell matches photo p.1 in type and proportion, with no regression versus stage-5. Openings 3.5 — the stage-5 fix works: the shingled long facade is now two bays up and two down as photographed, and the door sits on the east gable end, though sash remain tall and the four completely different, asymmetrical facades of Section 7 are still regularised. Features 3.5 — tall pale stone and shorter dark brick chimneys are correctly distinguished and their caps are reduced from the stage-5 slabs, though caps remain heavy and the ell/carport arch is not legible. Materials 3 — the shingle-versus-white-clapboard contrast of the photo is only weakly rendered, the long facade reading pale tan rather than weathered shingle. Footprint 2.5 — assumptive nearest match on Post Rd frontage including ell/additions beyond the documented core, hence too-big and below the pass bar.
