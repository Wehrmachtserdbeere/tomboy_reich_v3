# HOI4 Project Rules

## 1. Environment

- Operating System: Windows 11
- Hearts of Iron IV Install Path: `I:\SteamLibrary\steamapps\common\Hearts of Iron IV`
- Mod Path: `C:\Users\Strawb\Documents\Paradox Interactive\Hearts of Iron IV\mod\tomboy_reich_v3`

When the user refers to the game installation or the mod without specifying a path, use the corresponding paths above.

## 2. User Terminology and Slang

The user may use shorthand, informal terminology, or slang when providing instructions. Interpret these terms according to the definitions below.

- **TAG:** A country's three-character Hearts of Iron IV country tag, such as `SOV`, `GER`, or `USA`.
- **TAG's states:** States whose applicable historical `owner` is the specified TAG. For example, "Get all vanilla SOV states" means searching the vanilla game's `history/states/` directory for state files whose applicable historical configuration contains `owner = SOV`.
- **TAG cores:** States containing an applicable `add_core_of = TAG` entry.
- **TAG claims:** States containing an applicable `add_claim_by = TAG` entry, where supported by the relevant file structure.

Do not confuse ownership, cores, and claims. They are distinct concepts.

## 3. State File Interpretation

When examining Hearts of Iron IV state history files:

- Treat the default historical configuration as the primary configuration unless the user specifies otherwise.
- Any dated configuration block, such as `1939.3.14 = { ... }`, must be excluded from ordinary default-configuration searches and extractions.
- This applies to **all dates**, regardless of year, month, day, or position within the file.
- Identify and record every dated configuration block encountered, including multiple blocks within the same file.
- At the end of the response, report all affected state IDs using this format:

`The following files included dated entries: [STATE_IDs separated by commas].`

- Do not interpret entries inside dated configuration blocks as belonging to the default configuration.
- Preserve the distinction between default historical data and dated historical changes.

## 4. File Modification and Safety

- Never modify files unless the user explicitly requests modifications.
- Never modify files outside the scope of the user's instructions.
- Preserve existing formatting, comments, and unrelated data whenever possible.
- Do not silently remove, overwrite, or replace existing ownership, core, claim, or province entries.
- Before large-scale modifications, explain the intended changes and identify the affected files.
- Create backups before large-scale modifications.
- After modifying files, verify the changes by reading the resulting files.
- Report the exact files modified, the changes made, and any verification failures.

## 5. General Working Guidelines

- Prefer bulk-processing scripts over repetitive individual file operations when practical.
- Avoid unnecessary directory listings, repeated searches, and rereading files.
- Never invent state IDs, province IDs, country tags, or historical data.
- Clearly distinguish between verified information and assumptions.
- Report missing files, ambiguous results, malformed entries, and other errors.
- Preserve the original ordering of entries unless the user requests sorting or reorganization.

## 6. Special Instructions

When working with files containing references to "Natsuki" or the country tag "NAT":

- Treat existing references to Natsuki as important project content.
- Do not remove, rename, overwrite, or otherwise alter those references unless explicitly instructed by the user.