# JUDGE 80004272 Kleinschmidt, T. H., House — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3, features 4, materials 3.5, footprintFit 3, mean 3.4
- Largest discrepancy: East/north porch and tower attic read as flat slabs in iteration-3; semicircular first-floor heads and rubble basement line weak. Plain rectangular footprint has no tower/bay/porch articulation (all proud).
- Judge fix: Stage 4: porch fascia strips N+E, semicircular head discs on north first-floor windows, tower attic band, basement accent line. Rendered iteration-4-judge.png.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3.5, features 4, materials 3.5, footprintFit 3, mean 3.5
- Verdict: PASS
- Reason: FootprintFit=3.0 (identity/main block rooted, articulation proud — labelled mismatch, not wrong building), no category <3, mean 3.5. Features=4 for tower/onion, loggia, porch, spindle gable, fish-scale, chimneys, dining bay. Borderline pass; do not promote without noting footprint mismatch.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.
