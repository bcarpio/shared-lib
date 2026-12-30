# shared-lib

Tiny Python library used as the **producer** repo in the OutcomeOps cross-repo
symbol-resolution test pair. Its consumer is `consumer-app`, which imports and
calls these functions across the repo boundary:

- `shared_lib.math_utils`: `add`, `multiply`
- `shared_lib.string_utils`: `shout`, `whisper`

## About

This is a synthetic test fixture for [OutcomeOps](https://github.com/bcarpio/outcome-ops-ai-assist), used to test cross-repo symbol resolution. It pairs with [`consumer-app`](https://github.com/bcarpio/consumer-app) and [`eng-consumer`](https://github.com/bcarpio/eng-consumer). Licensed under the [Apache License 2.0](LICENSE).
