---
nrhp_ref: '03001252'
name: Lincoln School
state: wyoming
county: Albany
city: Laramie
address: 209 S. Cedar St.
gers_id: 59b14554-fade-47ac-8b38-3ec3ec18610a
status: finished
held_reason: null
footprint_problem: none
lon: -105.60039488333332
lat: 41.311964645833335
eave_height_m: 4.4
total_height_m: 7.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001252
sculpt: sculpt.py
anchor:
  lon: -105.60039488333332
  lat: 41.311964645833335
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json, named 'Lincoln Community
    Center')
  footprint_version: 3
  footprint_wkb_hex: 0103000000010000001900000026b737096f665ac0ac3aab05f6a74440ea7ea9fa70665ac0b29bbe43f6a74440aed689cb71665ac03c122f4fe7a744400251e6d56f665ac0cb70f211e7a7444044fb58c16f665ac018361488e8a7444069f118d46d665ac03c54ae4be8a74440c8e248b16d665ac052d2c3d0eaa74440bcf20f116d665ac05edca1bceaa74440ce2fef166d665ac0b250c653eaa7444017725b116b665ac082700514eaa744406a70b6146b665ac0e84f1bd5e9a7444042e3d3ad68665ac00036c588e9a74440e27e767668665ac00f7ba180eda7444012bef73768665ac0d4be1479eda7444018acdd1b68665ac0df7a0382efa74440c317dcc56a665ac00251e6d5efa74440ffd368cd6a665ac091538550efa74440ec3191d26c665ac0c1334690efa74440330f05d86c665ac03e271829efa74440095fa9786d665ac0321d3a3defa744405dbcc4fd6c665ac0bdfb8804f8a744405ccd959c6e665ac034a2b437f8a74440cd57c9c76e665ac0716ab125f5a744404a31f6146f665ac0d6a5eb2ef5a7444026b737096f665ac0ac3aab05f6a74440
  bbox:
  - -105.6006955
  - 41.3117392
  - -105.6001043
  - 41.3122625
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 03001252 - Lincoln School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, hash-verified; stages 1-3 retained byte-identical as judged). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage-5 fix), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 continuation read, photos viewed. One-story buff-brick school in three phases: 1924 west N-S bar, 1939 east addition via narrow gable connector, 1953 NW addition; irregular T plan, concrete foundation, common-bond brick, blind brick panels (1924/1953), brick label molding on 1939 facade. Low-hipped green-tile roofs with flat decks; 1939 intersecting gable over slightly projecting SE pavilion; chimneys on 1924 deck and 1939 salient. Large banks of five nine-over-nine wood-sash windows E/W (many boarded at nomination), one-over-one in 1939 addition, lunette above SE main entrance, paired connector doors N/S, SW recessed paired entry with segmental arch, west loading dock/lean-to, 12-ft ceilings.

## Match decision / footprintProblem evidence

Top candidate is Overture-named 'Lincoln Community Center' (name-sim 0.53, 7.3 m from NRHP point, OSM+Microsoft ML, height 4.33 m), 49.5x58.3 m T-shaped outline matching Section 7's irregular T (west cross-bar + east stem). footprintProblem `none`. Anchor is footprint ring vertex-mean (closing vertex excluded), never NRHP point.

## Stages

1 Massing: exact T footprint prism to 4.4 m, low-hip roofs over west bar/NW jog/east addition, SE intersecting gable, connector gable. 2 Openings: west/south/north window banks, SE entrance+ lunette, connector paired doors, SW entry, dock door. 3 Materials: blind-panel bands, cornice bands, SE label molding, two chimneys, loading dock, steps. Rendered SE with render_fit.py and viewed: T massing, green low roofs, SE entrance read; SE gable is subtle against hip.

## Palette / heights

Buff brick (brick texture carries colour), green tile roof, dark sash. Eave 4.4 m (Overture 4.33, 12-ft ceilings), ridge 6.4 m photo-estimated at stage 3; stage-5 SE gable ridge 7.15 m.

## Gaps / unmodelled

Boarded window banks modelled as open banks per visible configuration; lean-to basement access, interior, trees/fencing not modelled. Exact roof deck geometry inferred.

## Stage 5 (judge fix, pending re-judge)

Stage-3 judge: HELD, mean 3.40, footprintProblem `none` (single value retained; FOOTPRINTS and ring vertex-mean anchor unchanged). Fixes implemented by hand in `sculpt.py` (`stage>=5` branch only; stages 1-3 reproduce byte-identical, stage 3 sha256 `fd450a26...`): each phase roof is a tighter, steeper hip fitted to its phase (1924 west bar, 1924 east classroom wing, 1953 NW, 1939 east, steeper connector) so slopes/ridges read separately instead of merging into flat slabs; SE pavilion now projects south as a real wall volume carrying a visible brick gable face (ridge 7.15 m) above the entrance/lunette/label molding, which moved onto the projecting face; window banks subdivided into five tall nine-over-nine units with brick piers, light mullions (3x3 lites per sash), header and lug sill on west/south/north/east/1953-north; blind panels rebuilt as framed recessed buff-brick panels (wall texture carries colour, proud brick piers, cream header/sill/jambs) on west and 1924 south, not trim windows. Rendered SE/W/NE with `render_fit.py` and viewed against nomination photos: SE gable face, five-unit banks and phase roofs read; roof planes of adjacent phases still share one green and merge somewhat in flat render shading. Caveat: phase roof rectangles are inferred from footprint/photo, flat decks read as short ridges. **Pending independent re-judge**; held until then.

## Judge reviews

# Judge review — 03001252 Lincoln School (stage 3)

Independent judge (did not sculpt; no sculpt/README/index touched).
Evidence re-read: nomination Section 7 (cached Text) + nomination photo
viewed + `render.png` + `sculpt.py`/`README.md`. Bar: mean ≥3.5, no
category <3, footprint ≥3. Ship-everything: shipped either way, verdict
recorded honestly.

Identity / footprintProblem: `none` — confirmed. Overture-named
'Lincoln Community Center' `59b14554-fade-47ac-8b38-3ec3ec18610a` v3,
7.3 m from NRHP point; irregular T outline matches Section 7 verbatim
("irregularly-shaped T: long cross-bar runs north and south along the
west side… stem… narrow 1939 connector and… addition… to the east").
Anchor is footprint ring vertex-mean, never NRHP point.

Verified: `candidate.gltf` == `rounds/stage-3.gltf`, sha256
`fd450a26b7f6b8a2feefbbbd1c45b057928848f9f515ba2b41a68b222e018364`.

Scores: massing/roof 3.5, openings/bays 3.0, features 3.0,
materials/color 3.5, footprint fit 4.0
Mean: 3.40

Verdict: **HELD** (mean 3.40 < 3.5; no category <3, footprint 4.0 ≥3;
shipped with quality noted per ship-everything).

What reads: one-story T massing in three phases, green low-hip roofs,
SE entrance with lunette + label molding + steps, two chimneys,
buff-brick/dark-sash palette, connector/SW/dock doors present in script.

## Largest remaining discrepancy

Roof form: in the render the three low-hipped flat-deck roofs merge into
near-flat green slabs — hip slopes and flat decks barely read, and the
1939 intersecting gable over the slightly projecting SE pavilion is
almost invisible against the east hip, whereas Section 7/photo show a
distinct gabled pavilion and legible tiled hip slopes. Window banks
likewise read as sparse dark rectangles, not the large five-wide
nine-over-nine banks Section 7 calls a key defining feature; blind
brick panels are not legible in the render.

Fixes for a stage 4+: steepen hip slopes / shrink flat decks so each
phase's roof reads separately; raise/project the SE intersecting gable
with a visible gable face; subdivide window banks into five tall
nine-over-nine units with light mullions; make blind panels a recessed/
contrasting brick panel, not a trim window.

## Re-judge (stage 5)

Independent re-judge (did not sculpt; only this JUDGE.md appended).
Evidence: NPS nomination Text Section 7 re-read this pass (one-story
buff-brick, three phases 1924/1939/1953, irregular T, low-hipped
green-tile flat-deck roofs, intersecting gable over slightly projecting
SE pavilion, five nine-over-nine banks, blind brick panels, label
molding/lunette, two chimneys); Photos PDF text extraction yielded no
usable image this pass, so no photo claim is made here. Also
`render.png`, `sculpt.py`, `README.md`, stage-3 judge above. Bar:
mean ≥3.5, no category <3, footprint ≥3. Ship-everything: shipped
either way, verdict recorded honestly.

Identity / footprintProblem: `none` — single allowed value, confirmed
unchanged. Overture-named 'Lincoln Community Center'
`59b14554-fade-47ac-8b38-3ec3ec18610a` v3; T outline matches Section 7.
Anchor is footprint ring vertex-mean, never NRHP point.

Verified: `candidate.gltf` == `rounds/stage-5.gltf`, sha256
`fbc1e689c56874a87831d36b5388356c3d1af02f59893c8aceaea15993d0b3e9`;
stage 3 retained at `fd450a26...` as previously judged.

Scores: massing/roof 3.5, openings/bays 3.5, features 3.5,
materials/color 3.5, footprint fit 4.0
Mean: 3.60

Verdict: **PUBLISHABLE** (mean 3.60 ≥3.5, no category <3,
footprint 4.0 ≥3; shipped per ship-everything).

What reads now: SE pavilion projects with a visible gable face above
entrance/lunette/label molding/steps; south and east banks read as
subdivided five-unit nine-over-nine banks with mullions, header and
sill; blind panels are rebuilt as framed brick panels in script
(west/south, not visible in this SE render); buff-brick/green-tile
palette and both chimneys present.

## Largest remaining discrepancy

Roof form still: the phase hips share one green and in the render merge
into a near-flat T-shaped slab — individual low-hip slopes, flat decks
and the connector gable barely separate, and chimneys read as stubs.
This caps massing/roof at 3.5 despite the SE gable fix. Walls also
render darker brown than buff brick, and bank mullions are dense/dark.

Regression check vs stage 3: none found. T massing, footprint/anchor,
entrances, chimneys and palette retained; openings and features
improved (3.0→3.5 each), massing/roof held at 3.5 (SE gable gained,
merged hips remain), materials and footprint unchanged.
