# Architecture

The repository separates reusable teaching implementations (`src`), practice prompts (`exercises`), reference examples (`solutions`), learning notes (`notes`) and CLI tools (`projects`). Tests import implementation modules without needing a web server. The five CLI tools use argparse and the standard library. The sample CSV is synthetic. The task tool persists JSON to a user-selected file; other tools do not persist application state. The file organiser produces a preview only.
