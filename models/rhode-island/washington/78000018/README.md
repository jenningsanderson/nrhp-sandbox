---
nrhp_ref: '78000018'
name: Kingston Railroad Station
state: rhode-island
county: Washington
city: South Kingstown
address: Kingston Rd.
gers_id: 852d7ad8-899a-433c-9b67-e1781830a14e
overture_version: 3
status: finished
lon: -71.560650525
lat: 41.4840322
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000018
sculpt: sculpt.py
anchor:
  lon: -71.560650525
  lat: 41.4840322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006fc8505fe0e351c05dab98a5f8bd44404496bb85e4e351c0b35f77baf3bd444092955f06e3e351c0a38a2ce3f0bd4440f36789dfdee351c04dd64dcef5bd44406fc8505fe0e351c05dab98a5f8bd4440
  bbox:
  - -71.5608229
  - 41.4839138
  - -71.5604781
  - 41.4841506
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: bcb80fba-9075-420f-9860-e376799e1258
  judge_agent: 15d7447e-98d9-4940-a156-b246223490c4
  fix_agent: 3b84f660-09b7-4806-8692-ae5a97b47588
  rejudge_agent: 9ae090f3-5d1d-473a-b2cb-2e0f81d61dd7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000018 — Kingston Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000018.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1875 Victorian station: small frame structure, seven bays long x three deep (76x30 ft), one-and-a-half-storey gabled with raised flat-roofed central section reading as a tower, ridge not above flanker ridges (photo 1 from west across tracks).
- Smooth horizontal boarding to eaves, clapboard above; generous frieze + wide overhanging cornice interrupted by tower capping cornice on large curved brackets. Segmental-head windows, heavy dentilled cornices, 2/2 sash; tower upper windows paired.
- Four symmetrically placed doorways (two east, two west); semi-hexagonal oriel centred at each end between two windows. Shed canopy full length of track (east in text) side on slim square chamfered piers over 15.5ft platform; concave canopies at ends on Stick brackets. Contrasting repaint colours.

## Match decision

Chosen candidate 0 (852d7ad8) score 29.4 dist 26.0m area 324.9m2, Overture name 'Kingston Station and Museum': named identity; rotated rectangle 27.0x12.2m vs documented 23.2x9.1m building — excess width modelled as track-side canopy/platform, building walls inset. Mapillary panorama search 300m: 0 panoramas, no imagery used, no attribution owed. Rejected 42.6m2 neighbour and Kingston Tower 131m.
Chosen GERS 852d7ad8-899a-433c-9b67-e1781830a14e (Overture 2026-12-16.0 version 3, area 324.9m2).
Anchor = footprint ring vertex-mean (-71.560650525, 41.4840322), never the NRHP point [-71.56020432099996, 41.48418260100004].

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 4.4m /
   total 7.4m from documented storeys/form and photos
   (Overture height: 3.823753833770752).
Gaps/inference: Footprint excess width assigned to canopy/platform; oriels are hexagonal cylinders, mirror centre panel not modelled; dentils are bands. Unseen elevations follow the documented
rhythm; fine ornament is bands/blocks; lettering/signage is plain bands,
not modelled text.

Stage-5 (judge fixes): walls inset to documented 23.2x9.1 m within footprint, excess visibly canopy/platform; full-length track-side (-v/east) shed canopy on slim square piers with bracket caps/spandrels over platform, concave end canopies on brackets; flat central roof at flanker-ridge height with paired upper windows; seven-bay rhythm, segmental windows, four symmetric doorways; contrasting trim, clapboard gables/tower upper vs boarding below. Panelized; explicit colours.

Stage-7 (re-judge fixes): central section simplified to one flat roof at 6.88 m, below the 7.0 m flanker ridges, with a single thin capping cornice -- stacked band/bracket slabs removed (Section 7: flat-roofed, roofline not above flankers); pointed dormer roofs that read as invented turret end caps replaced by shallow segmental dormers (photo 1), token end-canopy bracket posts removed, small flat-roof chimney added from photo 1; segmental windows widened, wall/roof tones lightened toward the contrasting repaint. No fix rejected; footprint still exceeds the documented building, so held. Footprint/GERS/anchor unchanged; panelized walls, opening offsets and explicit base colours from stage-5 kept. Verified: `uv run python sculpt.py` exit 0, `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match), `render.png` re-rendered facing the principal facade and viewed against the nomination photo(s). Status held, publishable false, no scores claimed; JUDGE.md unchanged.

Stage-9 (final fix iteration, stage-7 re-judge): central flat roof thinned to a 0.09 m two-half slab inset from the flanker ridges with a trim cornice band (panelized striped grey slab removed, top at 6.79 m below the 7.0 m ridges); track-side canopy segmented into one panel per bay with gaps at the bay divisions and a trim fascia per panel, plus trim bay-division pilasters and proud trim surrounds on the lower windows/doorways so the seven-bay rhythm reads beneath it. No fix rejected; footprint still exceeds the documented building, so held. Footprint/GERS/anchor unchanged; panelized walls, opening offsets and explicit base colours kept. Verified: `uv run python sculpt.py` exit 0, `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match), `render.png` re-rendered facing the principal facade and viewed against the nomination photo(s). Status held, publishable false, no scores claimed; JUDGE.md unchanged.

## Judge reviews

# JUDGE — 78000018 Kingston Railroad Station

Final scores: 3/2.5/2/3/3 = 2.7
Verdict: HELD
Largest discrepancy: The defining full-length shed canopy on piers over the platform is entirely missing from the model.
footprintProblem: too-big

Scores are massing/openings/features/materials/footprint, judged independently against nomination Section 7 text and photos in cache-washington-4 and the sculptor render (render-78000018.png); no render.png was in the building dir. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3: long seven-bay block with raised central section and dormers reads as a station, but the central section has a pitched grey roof where Section 7 says flat-roofed, its roofline not above the flanker ridges.
- Openings 2.5: only a sparse subset of segmental-head windows/doors is shown; the symmetric four doorways and regular bay rhythm of photos 1/3 are not achieved, and tower upper paired windows read as one.
- Features 2: no track-side canopy, slim piers, platform, concave end canopies or Stick brackets — the building's signature features; end oriels are token blocks and frieze/cornice brackets are faint bands.
- Materials 3: uniform beige/grey versus smooth boarding below, clapboard above and contrasting repaint colours; no boarding distinction.
- Footprint 3: named 'Kingston Station and Museum' identity is certain, but the 27.0x12.2 m footprint exceeds the documented 76x30 ft (23.2x9.1 m) building; the excess was assigned to canopy/platform yet no canopy is modelled, so the footprint reads too big. README's unsure-match flag is about size/offset, not identity.

## Regression / detail pass

Under-complication of the silhouette: canopy/platform omitted entirely while dormers (secondary) are modelled. Regular segmental windows made sparse and irregular in size/height.

## Concrete fixes

1. Add the full-length shed canopy on slim square piers over a platform along the track side, plus concave end canopies on brackets.
2. Flatten the central section roof and keep it at/below flanker ridge height, with paired upper windows.
3. Restore seven-bay rhythm: segmental-head 2/2 windows and four symmetric doorways at regular spacing.
4. Inset walls to the documented 23.2x9.1 m within the footprint, assigning the excess width visibly to canopy/platform; add contrasting trim colours.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3/3.5/3/3 = 3.2
Verdict: HELD
Largest discrepancy: The central section roof renders as stacked grey slabs rising above the flanker ridges, with invented turret-like caps at both ends.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: long seven-bay station block with raised centre is recognisable and walls are inset, but the supposedly flat central roof reads as layered slabs above the flanker ridges, contrary to Section 7 (flat, not above flankers) and photo 1; end roof caps are invented over-complication versus stage-3. Openings 3: segmental windows and symmetric doorways are partly legible under the canopy and paired tower windows read, but the seven-bay rhythm is obscured. Features 3.5: the signature fix is implemented — full-length track-side shed canopy on slim piers over a platform, with end canopies — though brackets/oriels remain messy token forms. Materials 3: contrasting trim is present, but blue-grey lower walls/cream upper only loosely match smooth boarding below, clapboard above and contrasting repaint in photo 1. Footprint 3: named identity certain, but 27.0x12.2 m footprint exceeds documented 23.2x9.1 m building, excess now visibly canopy/platform, hence too-big. Held on mean. Candidate.gltf hash-matches rounds/stage-5.gltf (verified sha256).

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: The simplified flat central roof still reads as a heavy striped grey slab visually crowding the flanker ridges, and the lower seven-bay door/window rhythm is largely obscured by the canopy.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: long gabled station, raised centre and shallow segmental dormers match Section 7/photo 1; the single flat central roof below the flanker ridges fixes the stage-5 stacked slabs and invented turret caps, though its slab thickness remains heavy. Openings 3.5: paired tower windows and dormer segmental windows read clearly and lower arched openings are widened, but symmetric doorways under the canopy are not distinct. Features 3.5: full-length shed canopy on slim piers over a platform, end canopies and small chimney are present; brackets and end oriels remain token. Materials 3.5: lightened contrasting blue-grey lower walls, cream upper centre and grey roofs are closer to the contrasting repaint, with boarding/clapboard distinction still weak. Footprint 3: named identity certain, but the footprint still exceeds the documented 76x30 ft building, excess assigned to canopy/platform, hence too-big. No regression from stage-5; held on mean. Candidate.gltf hash-matches rounds/stage-7.gltf (verified sha256).

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/4/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: The lower segmental windows and symmetric doorways remain squat and partly obscured beneath the canopy compared with the tall openings in photos 1/3.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: long seven-bay gabled station with raised flat-roofed centre and shallow dormers matches Section 7/photo 1; the central roof is now a thin inset slab below the flanker ridges rather than the stage-7 heavy striped slab, though its grey planes still crowd the centre. Openings 3.5: paired tower windows and dormer segmental windows read clearly and trim surrounds/pilasters make the seven-bay lower rhythm legible beneath the canopy, but individual doorways are not distinct. Features 4: the signature full-length track-side shed canopy on slim piers over a platform is present and now segmented panel-per-bay with fasciae, with end canopies and a small chimney; brackets and end oriels remain token, and the panel gaps are a legibility device rather than the continuous shed roof in the photos. Materials 3.5: contrasting blue-grey lower walls, cream upper centre and grey roofs approach the contrasting repaint, with boarding/clapboard distinction still weak. Footprint 3: named identity certain, but the footprint still exceeds the documented 76x30 ft building, excess assigned to canopy/platform, hence too-big. No material regression from stage-7 (same envelope); passes the bar exactly. Candidate.gltf hash-matches rounds/stage-9.gltf (verified sha256).
