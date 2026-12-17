# Corroboration scope

`CorroborationScope.lean` separates an observation's independence from its fit
to the proposition. In this deliberately narrow model, corroboration is their
conjunction. It also models a proposer-controlled selector and two state
boundaries: unverifiable authority cannot warrant `authorized`, and a passing
result with a scope limit becomes `review`.

| Declaration | Bounded result |
| --- | --- |
| `corroboration_requires_independence` | Corroboration includes an independence premise. |
| `corroboration_requires_relevance` | Corroboration includes a relevance premise. |
| `independent_irrelevance_is_not_corroboration` | Independence alone does not support an unrelated proposition. |
| `controlled_selector_requires_authority` | High confidence in a proposer-controlled selector entails current selector authority. |
| `controlled_selector_requires_validation` | High confidence in that selector also entails independent validation. |
| `unverifiable_does_not_authorize` | An unverifiable effect cannot satisfy the model's authorization warrant. |
| `scope_limit_blocks_pass` | A scope-limited pass evaluates to review. |

These are logical boundaries, not an evidence engine. The module does not
decide whether two observers are actually independent, whether evidence is
relevant, whether a selector grant is authentic or whether an inference is
sound. `CorroborationScopeCases.lean` gives six concrete examples. Real use
should replace the Boolean-like premises with revision-bound records and a
challengeable support relation.
