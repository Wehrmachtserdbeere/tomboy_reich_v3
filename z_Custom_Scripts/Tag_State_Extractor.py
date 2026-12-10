import re
import json
from pathlib import Path


# Resolve paths relative to the mod root (this script lives in /z_Custom_Scripts/).
MOD_ROOT = Path(__file__).resolve().parents[1]
STATES_DIR = MOD_ROOT / "history" / "states"
STATE_NAMES_FILE = MOD_ROOT / "localisation" / "english" / "state_names_l_english.yml"
OUTPUT_DIR = MOD_ROOT / "z_Custom_Scripts"

# Matches a dated historical block opener, e.g. "1938.3.12 = {" or "1936.1.1 = {".
DATE_PREFIX_RE = re.compile(r"\d{4}\.\d{1,2}\.\d{1,2}\s*=\s*$")


def read_text(path):
    """Read a UTF-8 file, also handling a UTF-8 BOM."""
    return path.read_text(encoding="utf-8-sig", errors="replace")


def strip_comments(content):
    """Remove # comment lines/inline comments while preserving line structure."""
    return re.sub(r"(?m)#.*$", "", content)


def ask_for_tag(prompt):
    """Ask for a country TAG, validate it, and uppercase the input."""
    while True:
        raw = input(prompt).strip().strip('"').strip("'")

        if re.fullmatch(r"[A-Za-z]{2,4}", raw):
            return raw.upper()

        print("Please enter a valid TAG (letters only) without spaces or special characters.")


def ask_for_selection_type():
    """Ask whether to collect owner / core / claim states."""
    while True:
        raw = input(
            "Return which kind of states? [owner = TAG, add_core_of = TAG, add_claim_by = TAG] (owner/core/claim): "
        ).strip().lower()

        if raw in ("owner", "o"):
            return "owner"

        if raw in ("core", "c"):
            return "add_core_of"

        if raw in ("claim", "l"):
            return "add_claim_by"

        print("Please enter one of: owner, core, or claim.")


def is_date_open(content, brace_index):
    """Return True if the '{' at brace_index opens a dated block like '1938.3.12 = {'."""
    line_start = content.rfind("\n", 0, brace_index) + 1
    prefix = content[line_start:brace_index].rstrip()
    return DATE_PREFIX_RE.search(prefix) is not None


def find_dated_ranges(content):
    """Scan the file and return (start, end) index ranges of every dated block.

    The range covers everything strictly between the opening '{' and its matching '}'.
    """
    ranges = []
    depth = 0
    inside_dated = False
    block_start = None
    exit_depth = None

    for index, char in enumerate(content):
        if char == "{":
            if is_date_open(content, index) and not inside_dated:
                inside_dated = True
                # Depth BEFORE this brace opened; the block ends when depth drops back to it.
                exit_depth = depth
                block_start = index + 1

            depth += 1
        elif char == "}":
            depth -= 1

            if inside_dated and depth <= exit_depth:
                ranges.append((block_start, index))
                inside_dated = False

    return ranges


def get_state_id(content, fallback_name):
    """Extract the state ID from 'id = number' / 'id=number', falling back to the filename."""
    match = re.search(r"\bid\s*=\s*(\d+)", content)
    if match:
        return int(match.group(1))

    # Fallback: numeric prefix in the file name, e.g. "1040 - Alxa.txt".
    match = re.match(r"^(\d+)", fallback_name)
    if match:
        return int(match.group(1))

    return None


def get_state_names(names_file):
    """Read STATE_xxx entries and their localized names."""
    content = read_text(names_file)

    pattern = re.compile(
        r'(?m)^\s*STATE_(\d+)\s*:\s*"((?:\\.|[^"\\])*)"'
    )

    state_names = {}

    for match in pattern.finditer(content):
        state_id = int(match.group(1))
        raw_name = match.group(2)

        try:
            name = json.loads(f'"{raw_name}"')
        except json.JSONDecodeError:
            name = raw_name

        state_names[state_id] = name

    return state_names


def scan_states(tag, key):
    """Scan all state files for entries matching '<key> = <TAG>'.

    Returns (matched_ids, dated_report_ids). matched_ids contains only
    default-configuration matches; entries inside dated historical blocks are
    excluded but the files containing them are reported.
    """
    entry_pattern = re.compile(r"\b" + key + r"\s*=\s*" + re.escape(tag) + r"\b")

    matched_ids = set()
    files_with_dated_blocks = []

    for path in sorted(STATES_DIR.glob("*.txt")):
        content = strip_comments(read_text(path))

        # Locate dated blocks first so they can be excluded from normal matching.
        dated_ranges = find_dated_ranges(content)

        if dated_ranges:
            files_with_dated_blocks.append(get_state_id(content, path.name))

        for match in entry_pattern.finditer(content):
            position = match.start()

            # Skip matches that live inside a dated historical block.
            in_dated = any(start <= position < end for start, end in dated_ranges)
            if in_dated:
                continue

            state_id = get_state_id(content, path.name)
            if state_id is not None:
                matched_ids.add(state_id)

    return sorted(matched_ids), files_with_dated_blocks


def write_names_output(tag, matched_ids, state_names):
    """Write 1_<TAG>_states_names_l_english.yml with the required format."""
    lines = ["l_english:"]
    missing_names = []

    for state_id in matched_ids:
        name = state_names.get(state_id)

        if name is None:
            missing_names.append(state_id)
            line = f'  {tag}_STATE_{state_id}: "" #'.rstrip()
        else:
            name = name.replace("\n", " ").replace("\r", " ")
            line = f'  {tag}_STATE_{state_id}: "" # {name}'

        lines.append(line)

    output_file = OUTPUT_DIR / f"1_{tag}_states_names_l_english.yml"
    output_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return output_file, missing_names


def write_used_states_output(matched_ids):
    """Write 1_states_used.txt with '<ID>, <ID>, ...' on one line."""
    used_file = OUTPUT_DIR / "1_states_used.txt"
    used_file.write_text(", ".join(str(state_id) for state_id in matched_ids) + "\n", encoding="utf-8")

    return used_file


def main():
    print("=== TAG State Extractor ===\n")

    tag = ask_for_tag("\nEnter the TAG (e.g. GER): ")
    key = ask_for_selection_type()

    print(f"\nScanning {STATES_DIR} for '{key} = {tag}' ...")

    matched_ids, files_with_dated_blocks = scan_states(tag, key)

    if not matched_ids:
        print(f"No states found with '{key} = {tag}'. Nothing was written.")
        return

    print(f"Found {len(matched_ids)} state IDs (sorted ascending).")

    print("\nReading state names...")
    state_names = get_state_names(STATE_NAMES_FILE)

    names_file, missing_names = write_names_output(tag, matched_ids, state_names)

    if missing_names:
        print(f"Warning: {len(missing_names)} states had no name in state_names_l_english.yml:")
        print(", ".join(map(str, missing_names)))

    used_file = write_used_states_output(matched_ids)

    # Project rule: report every file that contained a dated configuration block.
    if files_with_dated_blocks:
        unique_ids = sorted({state_id for state_id in files_with_dated_blocks if state_id is not None})
        print(
            "\nThe following files included dated entries (excluded from this run's results): "
            f"[{', '.join(str(state_id) for state_id in unique_ids)}]"
        )

    print("\nDone.")
    print(f"Output saved to: {names_file}")
    print(f"Used states saved to: {used_file}")


if __name__ == "__main__":
    main()