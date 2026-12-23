# AUTHORITATIVE PROJECT METADATA — FIELDS SHOULD BE CURRENT

name: FxRates
display_name: drydock FxRates Refit Suite Uat Case
short_description: Drydock uat - FxRates_RefitSuite tests change management. It starts from a copy of a finished FxRates build, a currency rates service in Python with FastAPI and SQLite, and changes it in 12 phases. The phases cover a direct specification edit, change tickets, plain-text requests that Drydock must route to the right owner, two tickets that contradict each other, database changes, a batch of small changes and a request that nothing owns. After each change the kit checks which parts Drydock scheduled for rebuilding, then runs the 35 original FxRates checks plus a live check of each new behavior. The last phase changes nothing and must schedule nothing. Run with drydock uat FxRates_RefitSuite --original-run <FxRates run>. Source Repo: none, the kit is original.
stack: Python
version:
build_state:
build_sub_state:
last_analyzed:
last_planned:
last_built:
build_dir:
brand:
git_repo:
release_tag:
