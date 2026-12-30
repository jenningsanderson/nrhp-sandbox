---
nrhp_ref: 04001548
name: Commerce Block
state: wyoming
county: Converse
city: Glenrock
address: Fourth and Birch Sts.
gers_id: 7083c3dc-1293-49dd-a2ce-fd88c2d7de36
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; complex/multi-footprint: theater east extension inferred, second
  outline oversize vs documented extent'
lon: -105.8718826
lat: 42.8610847
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001548.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001548.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001548
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; complex/multi-footprint: theater east extension inferred,
    second outline oversize vs documented extent'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.8718826
  lat: 42.8610847
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000060000007459f1b2cb775ac06330da3e3f6e4540132e3fcbce775ac00f327f3b3f6e454001f15fc5ce775ac075560bec316e4540621c12adcb775ac034958fee316e45408c9bbfaecb775ac01428bdca356e45407459f1b2cb775ac06330da3e3f6e4540
publishable: false
gers_ids:
- 7083c3dc-1293-49dd-a2ce-fd88c2d7de36
- 7e6302f4-9a6e-4b65-bfe4-0af8a7e07065
---

# 04001548 - Commerce Block

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round,
hash-identical to candidate). Rendered from NW photo viewpoint (north + west
fronts) to `render.png`. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD stage 3 (mean 2.7) / stage 5 PENDING-REJUDGE**.

## Evidence

Section 7 + Photos PDF viewed: 1917-18, 2-storey dark-red brick L-shaped flat-roof block at SE corner Birch/Fourth (321 Birch in captions), 50 ft N x 142 ft W x 123 ft S x 42 ft theater east wall; brick pilasters with cream terra-cotta capitals + granite bases (N 3 segments, W 11), display windows/clerestories (part wood-siding infill), recessed entrances, upper 1/1 windows in recessed terra-cotta-sill surrounds, red/black pendent brickwork, terra-cotta cornice, stepped parapet with segmental pediments N+W bearing name, Empress Theater east extension + marquee, plain tan-brick/stucco E+S walls.

## Match decision

Accepted top candidate: point-in-footprint, name-sim 1.00 'Commerce Block', 696.3 m2, 15.5x44.9 m = stated 50x142 ft main block. **footprintProblem: primary footprint is main block only, missing L-shaped theater extension; contiguous candidate 7e6302f4 (332.9 m2, 25.5x13.1 m east of south end, 42 ft theater wall) included as second FOOTPRINT on dimension+contiguity convergence - total south extent ~41 m vs stated 123 ft (37.5 m), oversize flagged. Anchor = primary ring vertex-mean, unverified.** Stage 5: modelled theater east wall trimmed to u=28.2 so modelled south extent = 37.5 m = documented 123 ft (theater N-S 13.05 m vs 42 ft = 12.8 m); FOOTPRINTS unchanged, second outline still reaches u=31.7, so one-of-several/oversize flag stands.

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Independent judge: HELD, mean 2.7 (Massing 3.0, Openings 2.5, Features 2.5,
   Materials 3.0, Footprint 2.5); largest discrepancy = oversize,
   under-differentiated theater extension (dark-red, regular windows).
5. Fix round addressing judge fixes 1-4: theater trimmed to documented
   123 ft south extent, plain tan/stucco theater + main E/S walls with no
   regular windows, segmental stepped pediments (N centre, W near north end
   per photos) with white-stone coping + name letter blocks, stepped parapet
   with coping and pilaster step accents, granite pilaster bases (continuous
   pale base band removed), red/black pendent panels, terra-cotta sills/
   lintels, clerestory wood-siding infill, varied storefronts with recessed
   entrances/transoms/twin-leaf modified entrance, 1939 canted NW corner
   entrance, formed marquee (canopy/fascia/letter blocks/rods), two small
   roof chimneys from historic photo. Historic awnings not added: present in
   1920s photo, absent in 2004 nomination photos. Candidate = stage 5,
   PENDING-REJUDGE. Regression/detail check: upper windows regular 1/1 rhythm
   in 11 west + 4 north bays, pilaster rhythm retained; pediment/marquee/
   chimney silhouettes checked against photos; no unevidenced complexity.

## Palette / heights

2-storey block, parapet eave 8.2 m, segmental pediment top 9.4 m from photos (Overture ML height 6.45 m below parapet, not used).

## Gaps

Theater extension height estimated (7.0 m vs main parapet 8.2 m; no documented height); second footprint identity/extent still inferred and oversize vs 123 ft; clerestory infill/storefront variation simplified within regular bays; pediment/marquee lettering as plain blocks; historic awnings absent in 2004 photos, not modelled; Fourth St slope not modelled. footprintProblem: one-of-several, anchor unverified.

## Judge reviews

# 04001548 Commerce Block — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos, README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 97903a2ea272615422866c3ae75f8a5d5c2df9b887d26eb03f50f0c71276ecf7).

## Evidence summary
1917-18 two-storey dark-red brick L-shaped flat-roof block, 50 ft north x 142 ft west x 123 ft south x 42 ft theater east wall; brick pilasters with cream terra-cotta capitals and granite bases (north 3 segments, west 11), display windows/clerestories partly wood-siding infill, recessed entrances including 1939 canted corner entrance, upper 1/1 windows in recessed terra-cotta-sill surrounds, red/black pendent brickwork, terra-cotta cornice, stepped parapet with segmental pediments north and west bearing the name, Empress Theater east extension with marquee, plain tan-brick/stucco east/south walls, Fourth St slope. Primary footprint is main block only; a contiguous second footprint was inferred as theater extension, giving about 41 m south extent versus stated 123 ft (37.5 m).

Identity flag: multi-footprint
footprintProblem: one-of-several

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.7 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.7 < 3.5, Openings/Features/Footprint < 3. A multi-footprint model with an inferred, oversize theater extension must not pass on component appearance. Ship with honest quality noted; iterate.

## Largest discrepancy
The theater extension is oversize and under-differentiated: total south extent about 41 m versus documented 37.5 m, modelled as a lower dark-red brick box with regular windows, whereas the east/south walls should be plain tan brick/stucco and the theater component's height, marquee relationship, and extent need evidence. The L-plan therefore does not yet match the documented dimensions.

## Other discrepancies
- Segmental pediments are rectangular blocks without segmental profile, white-stone coping, or name lettering; stepped parapet detail is absent.
- Pilasters/capitals exist in code on north/west, but granite bases are replaced by a continuous pale base band and red/black pendent brickwork and recessed window surrounds/sills are missing.
- Storefronts are regularised: clerestory wood-siding infill, altered display windows, recessed entrances, transoms, and the canted corner entrance are not reproduced.
- Marquee is a plain accent box; historic awnings and street slope are absent.
- Render viewpoint shows mostly plain rear walls; front-facade claims rest on sculpt.py, which confirms the simplifications above rather than render artifact.

## Fixes
1. Verify theater-extension footprint/extent and height against dimensions and imagery; trim south extent toward 123 ft or document the discrepancy, and use plain tan/stucco for east/south walls.
2. Give pediments segmental profiles with coping/lettering blocks, stepped parapet, granite pilaster bases, pendent brick panels, and recessed surrounds with terra-cotta sills.
3. Model storefront variation: clerestory infill, recessed/canted entrances, transoms, and a proper marquee form.
4. Re-render from northwest corner photo viewpoint for re-judge.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer), against README evidence summary, stage-3 judge above, `render.png` (NW, north + west fronts), and `sculpt.py` geometry. `candidate.gltf` verified byte-identical to `rounds/stage-5.gltf` (sha256 5e62f58b71b4d875bb228e41c2956a7212a0810fcb6ef7e58f1dcd45b1d2be05). No NPS fetch needed; cached evidence sufficient.

Identity flag: complex-partial
footprintProblem: one-of-several

This is a multi-footprint model: the primary footprint is the main block only and the Empress Theater extension is a second, inferred contiguous footprint. Stage 5 trims the modelled theater east wall to u=28.2 so modelled south extent is 37.5 m = documented 123 ft (theater N-S 13.05 m vs 42 ft = 12.8 m), but the second outline still reaches u=31.7, its identity/extent remain inferred, theater height (7.0 m) is estimated, and the anchor is unverified. A complex-partial/multi-footprint model must not be passed on component appearance while that completeness question is unresolved.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: fails — mean 3.1 < 3.5 and Footprint 2.5 < 3, with multi-footprint completeness unresolved. Ship with honest quality noted; iterate.

## Largest remaining discrepancy
Inferred, oversize second footprint for the theater extension: the modelled L-plan now matches documented dimensions, but only by trimming inside an outline that extends about 3.5 m farther east, with no independent verification that this second footprint is the theater component, where its true east wall sits, or that its 7.0 m height is right. The plain tan/stucco differentiation is correct in principle, yet the extension still reads as a large pale blank box behind the main block.

Improved vs stage 3 (mean 2.7 -> 3.1), per-fix:
1. Theater extent/walls — improved in modelled dimensions and differentiation: south extent trimmed from about 41 m to documented 37.5 m, theater and main east/south walls plain tan/stucco with no regular windows; footprint identity/oversize and height remain unresolved (see above).
2. Pediments/parapet/pilasters — improved: stepped segmental-profile pediments N/W with white-stone coping and name letter blocks, stepped parapet with coping and pilaster step accents, granite pilaster bases replacing the continuous pale band, red/black pendent panels, and terra-cotta sills/lintels are present; pediments are stepped tiers rather than a true segmental curve, lettering is plain blocks, and granite bases render near-black.
3. Storefronts/marquee — improved: clerestory wood-siding infill, varied storefronts, recessed entrances with jambs/transoms, twin-leaf modified entrance, 1939 canted NW corner entrance, and a formed marquee (canopy/fascia/letter blocks/rods) are modelled; recess is suggested by jambs rather than true depth, the canted panel overlays a still-square corner mass, and historic awnings remain absent (correctly, per 2004 photos).
4. Re-render — done from NW photo viewpoint showing both fronts and the theater mass; east/south plain walls rest on `sculpt.py`.

Regression/detail check: upper 1/1 windows keep a regular rhythm in 11 west + 4 north bays with pilaster rhythm retained, not over-complicated; parapet step accents over every pilaster border on crenellation and should be checked against photos. Pediment, marquee and two small roof chimney silhouettes are evidenced; no unevidenced complexity added. Main regression/material flaw: window/storefront glass renders pale cream (shared terra-cotta accent), indistinguishable from clerestory infill and reading as boarded panels rather than dark display/upper windows, capping Openings/Materials.

Next fixes:
1. Independently verify the second footprint's identity, east-wall position and theater height against imagery/dimensions (no OSM Overpass), or document the oversize explicitly in the index; do not pass before this.
2. Decouple glass colour from terra-cotta accent (dark display/upper windows vs pale infill/trim), soften granite bases from near-black, and check parapet step accents against photos.
3. Give recessed/canted entrances true depth/cut corner, and render south/east views to verify plain walls, theater junction and marquee relationship.
