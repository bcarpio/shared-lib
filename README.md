# shared-lib

Tiny Python library used as the **producer** repo in the OutcomeOps cross-repo
symbol-resolution test pair. Its consumer is `consumer-app`, which imports and
calls these functions across the repo boundary:

- `shared_lib.math_utils`: `add`, `multiply`
- `shared_lib.string_utils`: `shout`, `whisper`
