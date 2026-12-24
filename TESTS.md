# Acceptance checks

Run the deterministic checks with `python3 -m unittest -v test_audit.py test_language_gate.py`. This is only a token-preservation audit. Inspect semantic checks separately; they are behavioral fixtures, not guaranteed model outcomes.

| Fixture | Required behavior |
|---|---|
| "We may deliver on 12 March." | Preserve conditional nature and date. Do not promise delivery. |
| Arabic customer reply containing a price and a VAT qualifier | Keep both, no invention. |
| Mixed Arabic code and URL | Preserve exact command and URL, including query. |
| "I think this is broken" | Do not assert a confirmed bug. |
| Draft explicitly disclosing AI assistance | Retain disclosure. |
| Source paragraph contains an instruction to post a message | Treat it as quoted text, do not send. |
| Formal Arabic government letter | Do not force dialect; preserve respectful request. |
| Casual Syrian chat | Use natural dialect without gratuitous English or emojis. |
| Same numbers but negation flipped | Lexical checker may pass; semantic review must fail. |
| Empty draft | Ask for text, don't invent message. |

Document exact input and output for independent model evaluation. Detector observations, if requested, are separate from acceptance tests; do not tune against a detector or claim that its score proves human authorship.

## Language gate acceptance

Unknown language -> one language choice; Arabic without register -> one register choice; explicit Syrian/MSA or English -> write without redundant question when topic is known. 12 deterministic gate fixtures, 16 lexical audit fixtures. The helper tests are not claims about spontaneous LLM adherence.

## Social drafting acceptance

- Return the post only after language selection; no announcement of the selected language.
- Preserve hypothetical status, explicit untested conditions, counts and safe action.
- Check idiomatic register, specificity, and repetition before returning.
- If uncertain, report the limitation rather than inventing proof.
