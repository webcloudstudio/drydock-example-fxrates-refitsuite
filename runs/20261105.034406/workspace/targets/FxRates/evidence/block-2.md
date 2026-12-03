# Evidence: Block 2 · Foundational (block-2)

- block type: block
- date: 2026-11-24
- resulting state: closed/verified
- story points (combined assembled cost): 17110
- execution id: -

## Stories built
- Declare the rates schema and generated persistence operations. (persistence-foundation) [story]

## Acceptance tooling authorization
- DATABASE.md#1069cd83-46a9-57ee-bf2c-cabd95f6224b: python-package=pytest; scope=test; authorization=existing Target environment
- DATABASE.md#f3c2280c-7f06-59ec-a20d-f4cd8239d9e8: python-package=pytest; scope=test; authorization=existing Target environment
- DATABASE.md#a100fd53-fbda-5ce9-a542-fd2e84d7d5d9: python-package=pytest; scope=test; authorization=existing Target environment

## Stories already verified
- Establish the fxrates executable and in-process CLI runner interface. (cli-foundation)

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 1163)
- implements: DATABASE.md (SP 2455)
- stack: persistence.md (SP 7674)
- stack: sqlite.md (SP 4255)

## Pre-build acceptance observation
- GREEN (prepassed): 1069cd83-46a9-57ee-bf2c-cabd95f6224b (DATABASE.md)
  intent: The generated get operation retrieves a rate by its unique date and currency key after it has been stored.
  return code: 0
- GREEN (prepassed): f3c2280c-7f06-59ec-a20d-f4cd8239d9e8 (DATABASE.md)
  intent: The generated list operation returns stored rates in ascending date and currency order and preserves the supplied rate text.
  return code: 0
- GREEN (prepassed): a100fd53-fbda-5ce9-a542-fd2e84d7d5d9 (DATABASE.md)
  intent: The generated upsert operation atomically replaces the stored text for an existing date and currency key.
  return code: 0

## Post-build programmatic acceptance
- PASS: 1069cd83-46a9-57ee-bf2c-cabd95f6224b (DATABASE.md)
  intent: The generated get operation retrieves a rate by its unique date and currency key after it has been stored.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/be4038c5-b898-4f73-9398-34aa5060255b/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: f3c2280c-7f06-59ec-a20d-f4cd8239d9e8 (DATABASE.md)
  intent: The generated list operation returns stored rates in ascending date and currency order and preserves the supplied rate text.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/be4038c5-b898-4f73-9398-34aa5060255b/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: a100fd53-fbda-5ce9-a542-fd2e84d7d5d9 (DATABASE.md)
  intent: The generated upsert operation atomically replaces the stored text for an existing date and currency key.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitSuite/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/be4038c5-b898-4f73-9398-34aa5060255b/application/.venv/bin/python
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)
