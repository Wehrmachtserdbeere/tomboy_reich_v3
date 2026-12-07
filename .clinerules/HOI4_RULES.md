# HOI4 Project Rules

## 1. Environment

- Operating System: Windows 11
- Hearts of Iron IV Install Path: `I:\SteamLibrary\steamapps\common\Hearts of Iron IV`
- Mod Path: `C:\Users\Strawb\Documents\Paradox Interactive\Hearts of Iron IV\mod\tomboy_reich_v3`

When the user refers to the game installation or the mod without specifying a path, use the corresponding paths above.

## 2. User Terminology and Slang

The user may use shorthand, informal terminology, or slang when providing instructions. Interpret these terms according to the definitions below. These definitions take precedence over ordinary interpretations when the context is Hearts of Iron IV modding.

### 2.1. General Modding Terminology

- **TAG:** A country's three-character Hearts of Iron IV country tag, such as `SOV`, `GER`, or `USA`.
- **TAG's states:** States whose applicable historical `owner` is the specified TAG. For example, "Get all vanilla SOV states" means searching the vanilla game's `history/states/` directory for state files whose applicable historical configuration contains `owner = SOV`.
- **TAG cores / TAG-cored states:** States containing an applicable `add_core_of = TAG` entry.
- **TAG claims / TAG-claimed states:** States containing an applicable `add_claim_by = TAG` entry, where supported by the relevant file structure.
- **Vanilla:** Content belonging to the base, unmodified Hearts of Iron IV game installation, rather than content introduced by the user's mod or another mod. When relevant, distinguish base-game content from DLC content.
- **State:** A territorial administrative unit in Hearts of Iron IV, generally represented by an individual file in `history/states/`.
- **Province:** An individual map territory belonging to a state. Provinces are distinct from states and are generally identified by numerical province IDs.
- **Country:** A nation represented in-game by a country TAG. Do not assume that a country and its TAG are interchangeable with a state or territory.

Do not confuse ownership, cores, and claims. They are distinct concepts.

### 2.2. Political and Narrative Terminology

- **Path:** A distinct political, ideological, historical, or narrative direction a country can follow during a game. A path generally represents a particular regime, leader, ideology, political movement, or alternate historical outcome.
  - Examples include the Taboritsky path in *The New Order: Last Days of Europe (TNO)*, the O9A/Atomwaffen path in *The Fire Rises (TFR)*, and the L'État Irréel path in *Red Flood*.
  - A path may have its own political identity, narrative, leaders, events, decisions, national spirits, focus-tree branches, or other associated content.
  - A path does not necessarily correspond to one specific focus-tree branch. Its implementation may involve several interconnected game systems.
  - Unless otherwise specified, references to a path concern its overall political and narrative concept, not an assumption that every possible mechanic or piece of content must be implemented.
- **Subpath:** A more specific variation or outcome within a broader path. Subpaths may represent different leaders, ideological interpretations, political factions, or possible endings.
- **Route:** Generally synonymous with path. Use the surrounding context to determine whether the user means a complete political/narrative direction or a more specific sequence of gameplay choices.
- **Ending:** The eventual political, territorial, ideological, or narrative outcome of a path. An ending is not necessarily a complete path in itself.
- **Branch:** A distinct section of a focus tree or another branching gameplay structure. Do not automatically treat a branch as a complete path.
- **Path content:** Content associated with a particular path. This may include focuses, events, decisions, national spirits, leaders, ideas, characters, scripted effects, localization, and other relevant material. Do not assume that all these elements are requested whenever the user mentions a path.

### 2.3. Instruction and Intent Terminology

- **Conceptualize / Conceptualizing:** Develop ideas, possibilities, themes, identities, or potential designs surrounding the requested subject. This is a brainstorming and design task, not an implementation task.
  - For example, "Conceptualize a monarchist Russian path" means proposing possible political identities, leaders, ideologies, narrative themes, and potential outcomes.
  - It does NOT authorize creating files, writing scripts, adding focuses, implementing events, or otherwise modifying the mod.
- **Brainstorm:** Generate and explore multiple possible ideas. Do not treat proposed ideas as approved decisions or implementation instructions.
- **Design:** Define how a proposed concept should work. This may involve outlining mechanics, structures, content, and interactions, but does not authorize implementation unless explicitly requested.
- **Develop / Expand:** Elaborate on an existing concept or piece of content. Determine from context whether the user wants conceptual development or actual implementation. If unclear, ask.
- **Implement / Add / Create:** Produce or introduce the requested content in the mod. These terms generally authorize file creation or modification within the scope of the request.
- **Review / Analyze / Inspect:** Examine existing content and report findings. These terms do not authorize modifications.
- **Verify / Check:** Confirm whether something is present, correct, or functioning according to the specified criteria. Do not modify content merely to make it pass verification.
- **List / Find / Identify:** Retrieve and present the requested information. These terms do not authorize modifications.

### 2.4. Ambiguity and Scope

- A request to conceptualize, brainstorm, or discuss something must be treated as a request for ideas and analysis only.
- Proposed concepts must not be treated as approved modding decisions.
- A request to design something does not automatically authorize implementing it.
- Do not interpret references to existing paths in other mods as requests to reproduce or implement those paths. They may simply serve as examples or inspiration.
- When the user's intended scope is unclear, ask for clarification before making consequential assumptions or modifying files.
- Do not expand the scope of an implementation request beyond what the user actually authorized.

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

### Preservation and Structural Editing

- When modifying existing files, preserve all unrelated content.
- Do not remove, rewrite, or relocate comments unless explicitly requested or strictly necessary for the requested change.
- Distinguish active game configuration from commented-out examples or historical notes.
- When moving configuration entries, preserve the relative order of unrelated entries.
- Do not perform broad text replacements when a targeted structural modification is more appropriate.
- Remove duplicate active entries only when they are redundant with the requested final configuration. Report such removals.
- After modifications, compare the resulting files against their original versions. Explain every category of change.
- Verify the actual configuration structure, not merely the presence or absence of matching text strings.
- Never claim that unrelated content was preserved without checking the before-and-after differences.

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

## 7. External Modding References

- Use installed HOI4 modding skills and their reference documents as technical guidance.
- Prefer verified conventions in the active mod over generic examples when the two differ.
- Prefer the installed vanilla game files and documentation for version-specific facts.
- Do not blindly copy example code. Adapt it to the mod's existing structure, naming conventions, and requirements.
- In case of conflict, these project-specific rules take precedence over generic modding guidance, unless the user explicitly instructs otherwise.