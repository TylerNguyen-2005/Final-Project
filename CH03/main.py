"""
File System Explorer - Recursive Directory Search
COSC 2436 - Chapter 3: Recursion

This lab mirrors the book's "boxes within boxes" analogy using a
nested dictionary that represents a file system (folders containing
files and other folders).

You will implement four recursive functions:
    1. find_file(structure, target_name)
    2. count_files(structure)
    3. total_size(structure)
    4. print_tree_with_depth(structure, depth=0)  (stretch/bonus)

Remember the core recursion pattern from the reading:
    - BASE CASE: the simplest possible input (an empty folder, or a
      single file with no sub-contents) - this is where recursion STOPS.
    - RECURSIVE CASE: a folder that contains more items - this is where
      the function calls ITSELF on smaller pieces of the problem.

Missing a base case will cause infinite recursion (a stack overflow),
so be careful to always define one BEFORE writing the recursive case.
"""

def trace_enter(label, depth):
    """Print a message showing we are ENTERING a recursive call."""
    indent = "  " * depth
    print(indent + "-> entering: " + str(label))


def trace_exit(label, depth):
    """Print a message showing we are EXITING a recursive call."""
    indent = "  " * depth
    print(indent + "<- exiting: " + str(label))


def find_file(structure, target_name, current_path="", depth=0):
    """
    Recursively search the nested file system 'structure' for a file
    whose 'name' matches target_name. Return the full path (string) to
    the file if found, or None if it is not found anywhere.

    structure: a dict with keys:
        - "name": str
        - "type": "file" or "folder"
        - "size": int (only present when type == "file")
        - "contents": list of dicts (only present when type == "folder")

    Parallels the book's look_for_key() example.
    """
    # Build the path to this node so far (used for tracing and results)
    new_path = current_path + "/" + structure["name"]
    trace_enter(new_path, depth)

    # BASE CASE #1: a plain file
    if structure["type"] == "file":
        if structure["name"] == target_name:
            trace_exit(new_path + " (FOUND!)", depth)
            return new_path
        trace_exit(new_path, depth)

    # RECURSIVE CASE: a folder with contents to search
    if structure["type"] == "folder":
        for item in structure["contents"]:
            result = find_file(item, target_name, new_path, depth + 1)
            if result is not None:
                trace_exit(new_path, depth)
                return result

    # BASE CASE #2: searched every item, nothing matched
        trace_exit(new_path, depth)

    trace_exit(new_path, depth)


def count_files(structure, depth=0):
    """
    Recursively count how many files (not folders) exist anywhere inside
    'structure', including files nested inside sub-folders.

    Identify the base case carefully:
        - a single "file" node contributes exactly 1 to the count
        - a "folder" node contributes the SUM of counts of its contents
          (an empty folder contributes 0)
    """

    trace_enter(structure["name"], depth)

    # BASE CASE: a plain file always counts as exactly one file
    if structure["type"] == "file":
        trace_exit(structure["name"], depth)
        return 1

    # RECURSIVE CASE: sum the counts of everything inside the folder
    if structure["type"] == "folder":
        total = 0
        for item in structure["contents"]:
            total += count_files(item, depth + 1)
        trace_exit(structure["name"], depth)
        return total

    trace_exit(structure["name"], depth)


def total_size(structure, depth=0):
    """
    Recursively sum the sizes of every file nested anywhere inside
    'structure'. This mirrors the fact(x) = x * fact(x-1) accumulation
    pattern, except we ADD sizes instead of multiplying.
    """

    trace_enter(structure["name"], depth)

    # BASE CASE: a plain file contributes its own size
    if structure["type"] == "file":
        trace_exit(structure["name"], depth)
        return structure["size"]

    # RECURSIVE CASE: accumulate the sizes of everything inside
    if structure["type"] == "folder":
        running_total = 0
        for item in structure["contents"]:
            running_total += total_size(item, depth + 1)
        trace_exit(structure["name"], depth)
        return running_total

    trace_exit(structure["name"], depth)


# ---------------------------------------------------------------------------
# Task 4 (Stretch/Bonus): print_tree_with_depth(structure, depth=0)
# ---------------------------------------------------------------------------

def print_tree_with_depth(structure, depth=0):
    """
    Recursively print the file system tree, indenting each line based on
    how deeply nested it is (depth). Each recursive call should pass
    depth + 1 down to its children, so every stack frame has its OWN
    copy of the 'depth' variable (just like the fact() walkthrough in
    the reading).
    """
    print("  " * depth + structure["name"])

    # BASE CASE: a file has no children to recurse into
    if structure["type"] == "file":
        return

    # RECURSIVE CASE: print each child one level deeper
    if structure["type"] == "folder":
        for item in structure["contents"]:
            print_tree_with_depth(item, depth + 1)


def build_sample_file_system():
    """Builds a hardcoded nested dictionary representing a file system."""
    file_system = {
        "name": "root",
        "type": "folder",
        "contents": [
            {"name": "readme.txt", "type": "file", "size": 5},
            {"name": "photo.jpg", "type": "file", "size": 200},
            {
                "name": "documents",
                "type": "folder",
                "contents": [
                    {"name": "resume.docx", "type": "file", "size": 15},
                    {"name": "cover_letter.docx", "type": "file", "size": 8},
                    {
                        "name": "taxes",
                        "type": "folder",
                        "contents": [
                            {"name": "2022.pdf", "type": "file", "size": 40},
                            {"name": "2023.pdf", "type": "file", "size": 42},
                        ],
                    },
                ],
            },
            {
                "name": "music",
                "type": "folder",
                "contents": [
                    {"name": "song1.mp3", "type": "file", "size": 30},
                    {"name": "song2.mp3", "type": "file", "size": 33},
                    {
                        "name": "playlists",
                        "type": "folder",
                        "contents": [
                            {"name": "workout.m3u", "type": "file", "size": 1},
                        ],
                    },
    ],
            },
            {
                "name": "empty_folder",
                "type": "folder",
                "contents": [],
            },
        ],
    }
    return file_system


if __name__ == "__main__":
    sample_structure = {
        "name": "root",
        "type": "folder",
        "contents": [
            {"name": "readme.txt", "type": "file", "size": 120},
            {
                "name": "docs",
                "type": "folder",
                "contents": [
                    {"name": "notes.txt", "type": "file", "size": 200},
                    {
                        "name": "archive",
                        "type": "folder",
                        "contents": [
                            {"name": "old.txt", "type": "file", "size": 50},
                        ],
                    },
                ],
            },
            {"name": "empty_folder", "type": "folder", "contents": []},
        ],
    }

    print("=== Searching for notes.txt ===")
    found_path = find_file(sample_structure, "notes.txt")
    print("Result:", found_path)

    print("\n=== Searching for missing.txt ===")
    missing_path = find_file(sample_structure, "missing.txt")
    print("Result:", missing_path)

    print("\n=== Counting files ===")
    print("Total files:", count_files(sample_structure))

    print("\n=== Total size ===")
    print("Total size:", total_size(sample_structure))

    print("\n=== Tree view ===")
    print_tree_with_depth(sample_structure)
