# JUDGE 86003674 Lincoln Community Hall — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 4, openingsBays 3.5, features 4, materials 3.5, footprintFit 1, mean 3.2
- Largest discrepancy: True octagon + conical roof + vestibule/additions are strong evidence-form, but candidate polygon cannot contain octagon+vestibule+rear addition and has no octagon; east clapboard wing read blank.
- Judge fix: Stage 4 form-only: east-wing clapboard courses + restated windows, vestibule trim. Rendered iteration-4-judge.png. Octagon NOT shrunk to fit polygon.
- Final scores (stage 4 where applied): massingRoof 4, openingsBays 3.5, features 4, materials 4, footprintFit 1, mean 3.3
- Verdict: HELD
- Reason: FootprintFit=1.0 <3. Held evidence-form; needs footprint split/rematch in latest Overture.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.
