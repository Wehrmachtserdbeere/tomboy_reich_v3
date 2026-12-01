import re
import json
from pathlib import Path


OUTPUT_FILE = Path.cwd() / "z_Custom_Scripts" / "_extracted_victory_points.yml"


def read_text(path):
    """Read a UTF-8 file, also handling a UTF-8 BOM."""
    return path.read_text(encoding="utf-8-sig", errors="replace")


def ask_for_file(prompt):
    """Ask for an existing file path."""
    while True:
        raw = input(prompt).strip().strip('"').strip("'")
        path = Path(raw).expanduser()

        if path.is_file():
            return path

        print("File not found. Please try again.")


def ask_for_folder(prompt):
    """Ask for an existing folder path."""
    while True:
        raw = input(prompt).strip().strip('"').strip("'")
        path = Path(raw).expanduser()

        if path.is_dir():
            return path

        print("Folder not found. Please try again.")


def get_state_ids(yaml_path):
    """Extract STATE_xxx IDs from the provided YAML file."""
    content = read_text(yaml_path)

    matches = re.findall(
        r"(?m)^\s*(?:[A-Za-z0-9]+_)?STATE_(\d+)\s*:",
        content
    )

    return {int(state_id) for state_id in matches}


def find_state_files(folder):
    """
    Find state files whose names begin with a number.

    Examples:
        123 - Germany.txt
        123-Germany.txt
        123 Germany.txt
    """
    state_files = {}

    for path in sorted(folder.rglob("*")):
        if not path.is_file() or path.suffix.lower() != ".txt":
            continue

        match = re.match(r"^\s*(\d+)", path.name)

        if match:
            state_id = int(match.group(1))
            state_files.setdefault(state_id, path)

    return state_files


def get_provinces(state_file):
    """Extract province IDs from a state's provinces = { ... } block."""
    content = read_text(state_file)

    # Remove comments before looking for the provinces block.
    content = re.sub(r"(?m)#.*$", "", content)

    match = re.search(
        r"\bprovinces\s*=\s*\{",
        content,
        flags=re.IGNORECASE
    )

    if not match:
        return set()

    # Find the matching closing brace.
    start = match.end()
    depth = 1

    for index in range(start, len(content)):
        if content[index] == "{":
            depth += 1
        elif content[index] == "}":
            depth -= 1

            if depth == 0:
                block = content[start:index]
                break
    else:
        raise ValueError(f"Unclosed provinces block in {state_file.name}")

    return {
        int(number)
        for number in re.findall(r"\b\d+\b", block)
    }


def get_province_names(names_file):
    """Read VICTORY_POINTS_xxx entries and their localized names."""
    content = read_text(names_file)
    province_names = {}

    pattern = re.compile(
        r'(?m)^\s*VICTORY_POINTS_(\d+)\s*:\s*"((?:\\.|[^"\\])*)"'
    )

    for match in pattern.finditer(content):
        province_id = int(match.group(1))
        raw_name = match.group(2)

        try:
            name = json.loads(f'"{raw_name}"')
        except json.JSONDecodeError:
            name = raw_name

        province_names[province_id] = name

    return province_names


def main():
    print("=== Victory Point Extractor ===\n")

    # Ask for all paths first.
    states_yaml = ask_for_file("Path to the YML file containing STATE_xxx entries (usually in /localisation/english/...): ")
    states_folder = ask_for_folder("Path to the folder containing state .txt files (usually /history/states/): ")
    province_names_file = ask_for_file("Path to the YML file containing VICTORY_POINTS_xxx names (usually in /localisation/english/...): ")

    # Ask for the TAG.
    while True:
        tag = input("Enter the preferred TAG (e.g. DEN): ").strip()

        if re.fullmatch(r"[A-Za-z0-9_]+", tag):
            break

        print("Please enter a valid TAG without spaces or special characters.")

    print("\nReading state IDs...")
    state_ids = get_state_ids(states_yaml)

    if not state_ids:
        print("No STATE_xxx entries were found in the YAML file.")
        return

    print(f"Found {len(state_ids)} state IDs.")

    print("\nFinding state files...")
    state_files = find_state_files(states_folder)

    all_provinces = set()
    missing_states = []

    for state_id in sorted(state_ids):
        state_file = state_files.get(state_id)

        if state_file is None:
            missing_states.append(state_id)
            continue

        all_provinces.update(get_provinces(state_file))

    print(f"Collected {len(all_provinces)} unique province IDs.")

    if missing_states:
        print(f"Warning: Could not find files for {len(missing_states)} states:")
        print(", ".join(map(str, missing_states)))

    print("\nReading province names...")
    province_names = get_province_names(province_names_file)

    # Keep only provinces for which a VICTORY_POINTS name exists.
    entries = [
        (province_id, province_names[province_id])
        for province_id in all_provinces
        if province_id in province_names
    ]

    # Sort alphabetically by city name, then by province ID.
    entries.sort(key=lambda item: (item[1].casefold(), item[0]))

    missing_names = all_provinces - province_names.keys()

    if missing_names:
        print(f"Warning: {len(missing_names)} provinces had no VICTORY_POINTS name.")

    # Generate the output YAML.
    lines = ["l_english:"]

    for province_id, city_name in entries:
        city_name = city_name.replace("\n", " ").replace("\r", " ")

        lines.append(
            f'  {tag}_VICTORY_POINTS_{province_id}: "" # {city_name}'
        )

    OUTPUT_FILE.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8"
    )

    print(f"\nDone. Extracted {len(entries)} victory points.")
    print(f"Output saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()