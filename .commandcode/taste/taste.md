# Taste

## Code organization
- Prefers extracting sub-components within the same file (e.g. "make the selected code another component in this file") rather than splitting into separate component files. Confidence: 0.8

## Configuration
- Drives site content/UI defaults from the central data.json config file rather than hardcoding them in components ("make it changeable from data.json" for docs category collapse defaults). Confidence: 0.65
- Configuration values (e.g. third-party service action URLs/keys) live in the project's .env files — check env files for such values before asking the user to paste them ("you can find mailchimp action url in env", "check again"). When the user insists a value is there, re-read the files fresh (list hidden files, check mtime) instead of repeating that it's missing — .env can be modified mid-session and a stale read hides newly added values. Confidence: 0.75

## Tooling
- Uses lucide-react for icons ("use lucide icon") — default to it when adding icons. Confidence: 0.7

## Integrations
- When integrating third-party form services/libraries (e.g. Mailchimp), keep the project's existing form design and state handling ("use our existing forms design") instead of adopting the library's default markup/styles. Confidence: 0.7
