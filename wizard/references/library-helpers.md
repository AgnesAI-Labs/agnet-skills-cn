# Library helpers

Reference for the wizard template library. The `scripts/wizard-template.sh` library is project-owned, shared identically across all wizards, and never hand-edited. Use these helpers by contract when authoring a wizard script (the "Authoring the script from the template" section of SKILL.md).

## Helpers

- `stage`: clear the screen and start one focused task.
- `say`: print a plain instruction.
- `step`: print one action for the human.
- `note`: print supporting detail.
- `warn`: print a warning.
- `open_url`: open the target page.
- `ask`: capture a public value.
- `ask_secret`: capture a hidden value.
- `write_env`: persist one value to `.env`.
- `set_secret`: write a GitHub Actions secret.
- `set_var`: write a GitHub Actions variable.
- `pause`: wait for the human to finish a manual action.
- `confirm`: gate an irreversible action.
- `banner`: show the opening summary.
- `finish`: show what was written and what remains.

## Usage rules

- Open a URL before asking for the value behind it.
- Use `ask_secret` for secrets, never `ask`.
- Call `write_env` for every persisted value.
- Call `set_secret` only for values CI needs.
- Call `confirm` before an irreversible action.
- Keep each `stage` to one focused task: it clears the screen, and anything that scrolls away is lost to the human.
