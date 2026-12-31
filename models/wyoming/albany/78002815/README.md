---
nrhp_ref: '78002815'
name: Wyoming Territorial Penitentiary
state: wyoming
county: Albany
city: Laramie
address: Off WY 130
gers_id: 32070563-83cf-4ad2-a5d0-02eb603f1a79
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; complex: penitentiary modelled partial, west addition placement
  vs outline disputed by judge'
footprint_problem: one-of-several
lon: -105.6093152875
lat: 41.3124802625
eave_height_m: 7.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002815.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002815.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002815
sculpt: sculpt.py
anchor:
  lon: -105.6093152875
  lat: 41.3124802625
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000009000000fc1d8a02fd665ac0668929ecfda7444061a17b7bfc665ac0fd15325706a8444035cb0aea00675ac0df86bdf506a84440cab8f30e01675ac051ecb2a904a84440f4e1b43bff665ac063cd6d6704a844402435a3d5ff665ac0921447d4faa74440d6ae642200675ac094f8dc09f6a74440907ea081fd665ac0e26712abf5a74440fc1d8a02fd665ac0668929ecfda74440
  bbox:
  - -105.6094396
  - 41.3121847
  - -105.6091603
  - 41.3127124
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; complex: penitentiary modelled partial, west addition
    placement vs outline disputed by judge'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 78002815 - Wyoming Territorial Penitentiary

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-1..3.gltf` retained exactly as judged and
`rounds/stage-5.gltf`; `candidate.gltf` equals stage 5,
hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`)
and visually compared with the evidence photos. No generic generator, no photo
textures. Index/county README/JUDGE are the coordinator's; not touched.
Status: **PENDING RE-JUDGE** (stage-3 mean 3.10 HELD), publishable false.

Hashes (sha256): candidate = stage-5 `12976bf363e16c007ca16811ae4c3a41d4ce597da92e84e7699e844e02d47809`;
stage-3 `a9d9bdaa9a11bf1f58c2245dac4ab7afdc490668cb105d8dee468d56be25b158`;
stage-1 `5eb678ccd22461af5291f7234b1cabfc6d88bacfc49089d57f156f2d55650b91`; stage-2 `f5850439b353f13509f1b7ce39d29262d0ff13de454f5d1443302171f1780dfc`.

## Evidence

Section 7 + Photos PDF viewed (prison building view to west with silos/corral, view to southeast with west addition, west-wall stone detail, original-wing interior, watch chamber, warden's residence): complex of main prison building + warden's residence + brick-lined steam tunnel (location unknown). Main prison building: massive light-grey broken-ashlar sandstone, contrasting reddish-brown dressed quoins/voussoirs, central 2.5-storey gabled section (1889) with gabled front entrance centred on the east side, flanked north/south by end wings; original 1872 north wing 40x70 ft, elongated arched openings, mansard roof with segmental 6/6 dormers; south wing roof pitched as north but south wall extends beyond the roof as a parapet (parapetted gambrel), dormers removed; stuccoed brick addition west of the original building, hipped roof; two ceramic-block silos + connecting structure added along the east wall of the central section over the former main entrance (farm-era alteration); metal-sheet wing roofs, asphalt/wood-shingle central roof; massive chimneys shortened.

## Match decision / footprintProblem evidence

**Complex — matched building only.** The NRHP point falls in unnamed candidate `98a5bd68-a70b-4283-8239-dba99ccd31ae` (198.7 m2, 10.6x20.1 m, ~90 m south of the prison) — that is the **warden's residence** (single-storey stuccoed stone, hip-and-valley roof, south of the enclosure, photo 6). The principal building is candidate `32070563-83cf-4ad2-a5d0-02eb603f1a79` named exactly 'Wyoming Territorial Penitentiary' v2, 833.6 m2, 58.3x23.4 m envelope, 57.9 m north of the point; that footprint is modelled and the warden's residence and steam tunnel are excluded. **footprintProblem: one-of-several** (single value). Anchor is the prison footprint ring vertex-mean (closing vertex excluded), never the NRHP point.

## Stages

1 Massing: south wing with parapetted gambrel/mansard and south parapet wall, central gabled section (gable to east), wider north (1872) wing with mansard, stuccoed west addition with hip roof, two ceramic-block silos + link on the central east wall as photographed. 2 Openings/features: elongated arched windows lining wing walls and ends, central east entrance/windows/gable window, west-addition windows, segmental dormers on north-wing east and west slopes. 3 Materials/refinement: reddish-brown quoin strips, eave courses, stone base bands, two massive stone chimneys. Rendered NE (east front) with `pipeline/manual/render_fit.py` and viewed against photo 1 (view to west): wings, central gable, silos and arched rhythm read correctly. 5 Judge fix: stuccoed west addition moved from the central section to the south-west end of the original (north) wing per Section 7/Photo #2 and shrunk; silos reduced (r 2.7 to 1.95 m) and lightened to pale ceramic block with block courses and pale caps so the central gabled entrance and gable window read between them (kept, nomination-era); wing roofs rebuilt as true two-slope mansard/parapetted-gambrel profiles in pale grey metal, differentiated from the dark central shingle roof, south parapet retained; north-wing dormers enlarged to legible segmental dormers (south-wing dormers still absent); reddish-brown voussoir blocks added around the principal arched openings, quoins narrowed, base band toned to deteriorated grey stone with a reddish string line, chimneys rebuilt as shortened massive stone stacks on the central ridge. Re-rendered NE/east front (`render.png`) plus east elevation and west (Photo #2) views and viewed: entrance reads between the pale silos, mansard profile and dormers legible, addition at the north wing.

## Palette / heights

Stage 5: light-grey sandstone ashlar (texture carries the colour), reddish-brown dressed stone quoins/voussoirs, pale ceramic-block silos, pale grey metal mansard wing roofs vs dark central shingle roof. Wing eave 7.0 m, central ridge 12.2 m from photo proportions; Overture ML height 5.20 m is below eave and not used.

## Gaps / unmodelled

Warden's residence and steam tunnel excluded (one-of-several); silos are a non-historic farm addition modelled because the nomination photos/Section 7 document them in place — judge may direct removal for a restored-state model; wing/central/addition splits inside the stepped outline estimated; south-wing dormers correctly absent (removed); interior cells/trusses not modelled. Stage-5 containment disclosure: the footprint outline steps in south of y~17 beside the central section, so the southern part of the relocated west addition (evidence-based, Photo #2) and the outer halves of the east silos protrude beyond the outline, which appears to omit both; every other block was re-checked against the outline in local metres. Pending independent re-judge.

## Judge reviews

# Judge review — 78002815 Wyoming Territorial Penitentiary (stage 3)

Independent judge (did not sculpt this model), 2026-12-30. Very critical
pass against the nomination Section 7 text and Photos PDF captions/views
(NPS PDFs linked in README), README, `sculpt.py` and `render.png`
(northeast view of the east front). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Ship-everything rule: HELD means below the bar
and needing another fix round, not withheld. Judge touched only this
JUDGE.md; `sculpt.py`/README not edited. No Overpass used.

Candidate verification: `candidate.gltf` == `rounds/stage-3.gltf`,
byte-identical (`cmp` clean), sha256
`a9d9bdaa9a11bf1f58c2245dac4ab7afdc490668cb105d8dee468d56be25b158`,
matching the README hashes. README completeness: front matter complete
(ref/name/city/address/GERS/status/held reason/footprint problem/
lon-lat/heights/materials links/anchor with WKB + bbox/quality pending/
publishable false) and body carries Evidence, Match decision, Stages,
Palette/heights and Gaps. Gap in the record: Gaps does not disclose that
the modelled west addition and silos sit largely outside the footprint
outline (see footprint fit below); anchor `verified: false` and quality
`pending` are correct pre-judge states for the coordinator to update.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.0 | 3.0 | 2.5 | **3.10** | **HELD** |

## Evidence / identity / footprintProblem

Evidence: complex of main prison building + warden's residence +
brick-lined steam tunnel (location unknown). Main prison building:
massive light-grey broken-ashlar sandstone, contrasting reddish-brown
dressed quoins and window/door voussoirs, central 2.5-storey gabled
section (1889) with gabled front entrance centred on the east side,
flanked north/south by end wings; original 1872 north wing 40x70 ft
with elongated arched openings and a mansard roof with segmental 6/6
dormers; south wing roof pitched as the north but the south wall extends
beyond the roof as a parapet (parapetted gambrel), its dormers removed;
stuccoed brick addition west of the original building under a hipped
roof; two ceramic-block silos and connecting structure along the east
wall of the central section over the former main entrance (nomination-era
farm alteration, modelled as photographed — accepted, not directed to be
removed); metal-sheet wing roofs, asphalt/wood-shingle central roof;
massive chimneys shortened. Render shows the stepped wing/centre/wing
composition, elongated arched rhythm, south parapet strip, north-wing
dormers and the two silos masking the central entrance.

Identity: FIRM for the modelled principal building. The NRHP point falls
in unnamed candidate `98a5bd68-a70b-4283-8239-dba99ccd31ae` south of the
prison — the warden's residence (single-storey stuccoed stone,
hip-and-valley roof, Photo #6). The modelled footprint
`32070563-83cf-4ad2-a5d0-02eb603f1a79` is named exactly 'Wyoming
Territorial Penitentiary', 833.6 m2, 58.3x23.4 m envelope; name, size
and form converge. Anchor is the prison footprint ring vertex-mean,
never the NRHP point (verified flag still false).

footprintProblem: `one-of-several` (single value, as assigned) — the
named main prison building only; warden's residence and steam tunnel
excluded and labelled. That exclusion is correct and is not by itself
the reason for HELD. Footprint fit is nevertheless 2.5: in footprint
local metres the outline's west edge steps in to about x -1..-4 beside
the central section, but the modelled stuccoed west addition
(x -10.1..-4.2, y 4.0..17.5) sits largely west of/outside that outline,
the silo cylinders (centres x 11.3, radius 2.7) project well east of
the east outline, and the axis-aligned blocks ignore the outline's
slight tilt. The north wing itself fits the documented 40x70 ft well
(model about 22.3x11.9 m), so this is a placement/containment defect,
not an identity doubt.

## Largest remaining discrepancy

The west addition is in the wrong place relative to both evidence and
footprint: Section 7 puts the stuccoed brick addition west of the
original (north) building, but the model hangs a full hipped block off
the west side of the central section, outside the GERS outline, where
it will read on the map as mass the footprint does not contain — while
the east front that the render does show is dominated by two oversized,
dark reddish-brown silo cylinders that swallow the central gabled
entrance, with the mansard/parapetted-gambrel wing roofs reading as
plain hips and the segmental dormers as token bumps.

## Regression / detail check

Stage 3 adds reddish-brown quoin strips, eave courses, base bands and
two stone chimneys over stage 2 openings; no geometry regression seen
and the elongated arched openings stay regular. But quoins are
full-height corner boxes and window voussoirs are absent, the base band
is dark accent where Section 7 describes deteriorated grey stone to
about the three-foot level, wing (metal) and central (shingle) roofs are
one undifferentiated dark grey, and the shortened massive chimneys
render as small pale stubs. South-wing dormers are correctly absent.

## Specific fixes for next round

1. Move/reshape the stuccoed west addition to sit west of the original
   north wing within (or honestly reconciled to) the footprint outline;
   re-check every block and the silos against the outline in local
   metres and disclose any evidence-based protrusion in README Gaps.
2. Reduce/lighten the silos toward ceramic-block tone and photo scale so
   the central gabled entrance and gable window read between them; keep
   them (nomination-era) unless the coordinator directs a restored state.
3. Give the wing roofs a true mansard/parapetted-gambrel profile
   (steep lower slope) and enlarge the north-wing segmental dormers to
   legible 6/6 dormers; keep south dormers absent.
4. Add reddish-brown voussoirs around arched openings, tone the base
   band to deteriorated grey stone, differentiate metal wing roofs from
   the central shingle roof, and scale the chimneys as shortened massive
   stacks.
5. Re-render the east front (Photo #1, view to west) and a west view
   (Photo #2, view to southeast) so the addition placement can be judged.

## Re-judge — stage 5 (independent)

Independent re-judge (did not sculpt this model), 2026-12-31. Audit first:
`candidate.gltf` == `rounds/stage-5.gltf`, sha256
`12976bf363e16c007ca16811ae4c3a41d4ce597da92e84e7699e844e02d47809`,
matching the README hash; stage 3 retained at
`a9d9bdaa9a11bf1f58c2245dac4ab7afdc490668cb105d8dee468d56be25b158`.
Re-read Section 7 and viewed the Photos PDF (east front with silos)
sequentially from NPS (paced, no Overpass), against README and
`render.png` (northeast/east front). Pass bar: mean >= 3.5, no
category < 3, footprint fit >= 3. Ship-everything rule: HELD means
below the bar and needing another fix round, not withheld. Judge
touched only this JUDGE.md append.

### Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.5 | 3.0 | **3.40** | **HELD** |

### Evidence / identity / footprintProblem

Evidence: Section 7 — complex of main prison building, warden's
residence south of the enclosure, and brick-lined steam tunnel; main
building of light-grey broken-ashlar sandstone with contrasting
reddish-brown dressed quoins and voussoirs, central 2.5-storey gabled
section with east entrance flanked by end wings, original 1872 north
wing with elongated arched openings and a mansard roof punctuated by
segmental 6/6 dormers, south wing a parapetted gambrel (south wall
extending beyond the roof as a parapet, dormers removed), stuccoed
brick addition west of the original building, two ceramic-block silos
with connecting structure along the east wall of the central section,
massive chimneys shortened. Stage 5 fixes verified in render: silos
reduced and pale ceramic-block so the central entrance/gable window
read between them, reddish-brown voussoirs around the arched openings,
north-wing dormers legible with south dormers absent, pale metal wing
roofs differentiated from the dark central roof, addition relocated to
the north wing per README/Photo #2 (not visible in this east render).

Identity: FIRM for the modelled principal building. Footprint
`32070563-83cf-4ad2-a5d0-02eb603f1a79` is named exactly 'Wyoming
Territorial Penitentiary', 833.6 m2, 58.3x23.4 m envelope; the NRHP
point falls in the warden's residence candidate to the south, correctly
excluded. Anchor is the prison footprint ring vertex-mean, never the
NRHP point.

footprintProblem: `one-of-several` (single allowed value, as assigned)
— named main prison building only; warden's residence and steam tunnel
excluded and labelled. Footprint fit rises to 3.0 because the
containment defect is now disclosed in README Gaps: the southern part
of the relocated west addition and the outer halves of the east silos
protrude beyond an outline that appears to omit both. That
evidence-based protrusion, not identity, caps the score.

### Largest remaining discrepancy

The wing roofs still read as flat pale hips rather than a true
mansard / parapetted gambrel with a steep lower slope — in Photo #1
the north-wing mansard is a tall dark steep slope carrying the
segmental dormers, and the central gable rises as a prominent stone
triangle above the silos, where the model central roof and gable sit
low and the shortened chimneys remain small stubs on the ridge.

### Regression / detail check

No regression vs stage 3: stepped wing/centre/wing composition,
regular elongated arched rhythm, south parapet and absent south
dormers survive; silos, dormers, voussoirs and roof differentiation
improved as directed, and windows stay regular. Next round: steepen
the mansard lower slopes (darken the north mansard toward the photo),
raise the central east gable to photo prominence, scale the shortened
massive chimneys up, and re-render the west/Photo #2 view so the
relocated addition can be judged directly.
