def normalize(cwd, path):
    # Absolute paths start from root
    if path.startswith("/"):
        parts = []
    else:
        # Relative paths start from current directory
        parts = cwd.strip("/").split("/")
        if cwd == "/":
            parts = []

    for part in path.split("/"):
        if part == "" or part == ".":
            continue

        elif part == "..":
            if parts:
                parts.pop()

        else:
            parts.append(part)

    return "/" + "/".join(parts)
