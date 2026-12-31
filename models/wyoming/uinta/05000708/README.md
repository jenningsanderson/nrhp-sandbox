---
nrhp_ref: 05000708
name: Union Pacific Railroad Complex (Machine Shop)
state: wyoming
county: Uinta
city: Evanston
address: Main and 15th St.
gers_id: 091f9eb4-4b79-4efb-8719-047f885a4792
status: held
held_reason: 'judge HELD on identity/completeness gate despite numeric pass bar (mean
  3.6); ships with quality noted, iteration continues; complex: Machine Shop modelled
  only; 10 contributing buildings + turntable unmodelled'
lon: -110.96996985714284
lat: 41.27123912857143
eave_height_m: 8.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000708.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000708.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000708
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: 'judge HELD on identity/completeness gate despite numeric pass bar
    (mean 3.6); ships with quality noted, iteration continues; complex: Machine Shop
    modelled only; 10 contributing buildings + turntable unmodelled'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.96996985714284
  lat: 41.27123912857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000007000000788da72f15be5bc0ec1681b1bea24440c3d08f2b1abe5bc0a8120ab6b6a24440490f43ab13be5bc0c5a63a89ada244407b5dd08c0fbe5bc0865c0421b4a244401a040c8112be5bc00d480c4cb8a24440d3122ba311be5bc08f96b9afb9a24440788da72f15be5bc0ec1681b1bea24440
  bbox:
  - -110.9703473
  - 41.2709209
  - -110.9696991
  - 41.2714445
publishable: false
---

# 05000708 - Union Pacific Railroad Complex (Machine Shop)

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered (`render.png`,
render from SW long side + west end (Fig. 8 west elevation viewpoint)) and compared with the nomination/substitute photos.
No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence

Section 7 (Additional Documentation, Text PDF 102 pp digitized; Photos PDF NOT digitized, labelled as such -- Figures 2-9 drawings in Text viewed instead): complex of 11 buildings (Roundhouse, Machine Shop, Explosives Storehouse, Oxweld House, Oil House, Mineral Building, District Foreman's Office, Engineers' Wash Room, three yard buildings) + turntable over 15 acres. Machine Shop (1918): 100'-2" x 150'-2", 23' x 67' lavatory wing on north side, high-ceilinged engine bay along north side adjoining lower three-bay machine room, tracks full-length through engine bay, locomotive doors at east/west ends of engine bay, overscaled industrial steel-sash windows with hopper inserts in brick bays (4 east and west ends, 7 south), clerestory band, common red brick common bond, slightly pitched side-gabled composition roof, brick corbeling/spandrel panels, cast concrete lug sills; rehabilitated as events center.

## Match decision

Top candidate `091f9eb4` accepted as the **Machine Shop only**: point-in-footprint, score 120, polygon-overlap 1.00, 1,567 m2. Footprint in grid coords is a 30.6 x 46.1 m main block plus NE wing 7.3 x 24.7 m, matching the documented 100 x 150 ft shop + 23 x 67 ft lavatory wing -- identity by dimension convergence, not merely nearest. **Complex flag: the other 10 contributing buildings and the turntable (incl. the 28-bay Roundhouse) are NOT modelled**; they need their own GERS matches. Anchor unverified.

## Stages

1. Massing: main block + NE lavatory wing following outline; lower machine room SW, high engine bay NE with clerestory step, shallow roof caps.
2. Openings/features: 7 industrial windows SW side, 4 bays each end, locomotive doors at both engine-bay ends, clerestory band, wing windows, personnel doors.
3. Materials/refinement: parapet/corbel bands, concrete sill band, brick bay piers; red brick texture. Candidate = stage 3, PENDING-JUDGE.

5. Fix round (stage-3 judge HELD, mean 3.40; `rounds/stage-5.gltf` =
   candidate, **pending-rejudge**): shallow side-gabled composition roof
   with ridge/step along the long axis per Fig. 9 (machine-room slope up
   to the step, engine-bay slope down to its eave), undocumented
   clerestory window band removed; 7 south + 4+4 end industrial sash on
   one head/sill line with hopper divisions and concrete lug sills;
   large double-leaf locomotive doors with lintels at both engine-bay
   ends; lavatory wing at full 23x67 ft projection/height with own
   windows and personnel doors (incl. west-end double-leaf pair);
   stronger brick bay piers, spandrel panels, corbel bands. Skipped:
   other 10 contributing buildings + turntable (complex, own matches).

## Palette / heights

Common red brick, dark composition roof, dark steel sash, concrete trim. Machine-room eave 6.4 m, engine-bay/clerestory 8.8 m, cap 9.1 m, wing 4.2 m (Fig. 8/9 proportions; no documented heights).

## Gaps

- Photos PDF not digitized; form from Section 7 + Figures 7-9 drawings, no photographic check of current (rehabbed) state.
- Other 10 contributing buildings + turntable unmodelled (complex flag above).
- Clerestory/engine-bay split position estimated from section drawing.

## Judge reviews

# Judge — 05000708 Union Pacific Railroad Complex (Machine Shop) (Wyoming, Uinta County, stage 3)

Independent judge (not the sculptor), very critical, per SKILL.md judge loop.
Evidence: Section 7 + nomination photos viewed in the NPS cache
(`wyoming-2026-12-30/nps-cache/`; substitutes/not-digitized labelled where
applicable), README/sculpt.py read, `render.png` compared at the photo
viewpoint. Triangulation/render artifacts in the render were not counted
as geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 4.5 |
| **Mean** | **3.40** |

Verdict: HELD

Identity flag: COMPLEX — model is the Machine Shop only; the other 10 contributing buildings and turntable of the 11-building complex are unmodelled. Machine Shop identity itself is strong (dimension convergence). Photos PDF not digitized; judged against Section 7 pp.9-11 and Figures 7-9.

## Largest discrepancy

The roof/massing reads as two stacked flat-to-monopitch slabs rather than the documented slightly pitched side-gabled composition roof over a high north engine bay adjoining a lower three-bay machine room (Fig. 9 section). The raised clerestory window band along the step is not described in Section 7, the 23x67 ft north lavatory wing is barely legible as a stub in the render, and the west-end locomotive door — the defining opening of Fig. 8 — does not read at the engine-bay end. Bay rhythm (7 south, 4 ends) is broadly present but windows vary in apparent height/sill and brick corbel piers/spandrels and concrete lug sills are weak.

## Fixes (next round, in order)

1. Rebuild roof as a shallow side-gable (ridge along the long axis) with the engine-bay/machine-room step shown in Fig. 9; remove or evidence the clerestory band.
2. Make both locomotive doors large, double-leaf and unmistakable at the engine-bay ends; regularise the 7 south and 4+4 end industrial sash bays to one head/sill line with hopper inserts.
3. Give the north lavatory wing its full 23x67 ft projection and height, with its own openings/personnel doors.
4. Strengthen brick corbel piers, spandrel panels and cast-concrete lug sills; keep red common-bond brick/dark composition palette.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical, per repo-root
SKILL.md judge loop. Evidence: README, prior JUDGE.md, sculpt.py,
render.png, and cached Section 7 / Figures 7-9 in
`wyoming-2026-12-30/nps-cache/` (Photos PDF not digitized, labelled).
`candidate.gltf` verified byte-identical to `rounds/stage-5.gltf`
(sha256 d84fe022...). Render triangulation/shard lines were not counted
as geometry; sculpt.py was used to distinguish real openings from
render artifacts. Ship-everything/honest-quality rules apply.

Identity flag: **complex-partial** — Machine Shop identity itself is
correct/strong (100x150 ft + 23x67 ft wing dimension convergence,
point-in-footprint), but this is 1 of 11 contributing buildings; the
28-bay Roundhouse, other 9 buildings and the turntable remain
unmodelled. That omission is flagged separately from the component
scores and bars a pass for the NRHP property as modelled.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 4.5 |
| Mean | 3.60 |

Verdict: HELD

Pass-bar assessment: numeric bar met (mean 3.60 >= 3.5, no category
< 3, footprint 4.5 >= 3), but HELD on the complex-partial gate:
principal contributing resources remain unmodelled, so the modelled
component looking adequate does not pass the property.

## Largest remaining discrepancy

The property is still only the Machine Shop: Roundhouse, turntable and
the other contributing buildings are absent. Within the component, the
roof still reads in the render as two broad dark shed slabs meeting at
a step rather than a legible slightly-pitched side-gabled composition
roof (Fig. 9), and the west-end personnel door in sculpt.py overlaps
the adjacent end window bay, so the Fig. 8 west elevation opening
rhythm is not clean.

Comparison vs stage 3 (mean 3.40, HELD): **improved** overall.
Prior fixes: (1) roof/step — partly addressed: clerestory window band
removed and stepped slopes added, but gable legibility remains weak;
(2) locomotive doors + regularised 7 south / 4+4 end sash on one
head/sill line with hopper divisions — addressed in sculpt.py and the
end door now reads large in the render, except the overlapping west
personnel door noted above; (3) lavatory wing full projection/height
with own openings — addressed, though it still reads as a low rear
appendage in this viewpoint; (4) corbel piers/spandrels/lug sills —
partly addressed: piers/sills present, spandrel/corbel detail remains
thin trim bands. No category regressed vs stage 3.

Regression/detail check: south/end sash are regular in sculpt.py
(one head/sill line), but south bay spacing tightens at the last bay
(18.5 vs 6.5 m rhythm) and the west personnel-door/window overlap is
an opening-regularity defect. NE-side and wing window counts are
added without direct Section 7 counts — complexity without evidence,
kept subordinate. Silhouette: no chimneys/dormers/signage are
documented for the shop and none are invented, which is correct;
locomotive-door silhouette is now the right feature. Diagonal lines
in the render are triangulation, not modelled detail.

Concrete next fixes if HELD: (a) model or separately match the
Roundhouse, turntable and remaining contributing buildings, or keep
the complex-partial HELD flag permanently explicit in index/README;
(b) move/shrink the west personnel doors so they do not overlap the
end window, and restore even south bay rhythm or evidence the
tightened end bay; (c) make the side-gable ridge/step and eave
returns legible at the Fig. 8 viewpoint without re-adding a
clerestory band; (d) evidence or remove the NE-side window count.
