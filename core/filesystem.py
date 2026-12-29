
from core.node import Node
from core.path_utils import normalize


class FileSystem:

    def __init__(self):
        self.root = Node("/", "directory")
        self.cwd = "/"

    # Find a node using an absolute path
    def resolve(self, path):
        path = normalize(self.cwd, path)

        current = self.root

        if path == "/":
            return current

        parts = path.strip("/").split("/")

        for part in parts:
            if current.node_type != "directory":
                raise ValueError("Not a directory: " + part)

            if part not in current.children:
                raise ValueError("Path does not exist: " + path)

            current = current.children[part]

        return current

    # Find the parent directory and final name
    def resolve_parent(self, path):
        full_path = normalize(self.cwd, path)

        if full_path == "/":
            raise ValueError("Cannot modify the root directory")

        parts = full_path.strip("/").split("/")
        name = parts[-1]

        if len(parts) == 1:
            parent = self.root
        else:
            parent_path = "/" + "/".join(parts[:-1])
            parent = self.resolve(parent_path)

        if parent.node_type != "directory":
            raise ValueError("Parent is not a directory")

        return parent, name

    # Create a directory
    def mkdir(self, path):
        parent, name = self.resolve_parent(path)

        if name in parent.children:
            raise ValueError("Name already exists")

        parent.children[name] = Node(name, "directory")

    # Create a file
    def touch(self, path):
        parent, name = self.resolve_parent(path)

        if name in parent.children:
            raise ValueError("Name already exists")

        parent.children[name] = Node(name, "file")

    # Write content into a file
    def write(self, path, content):
        node = self.resolve(path)

        if node.node_type != "file":
            raise ValueError("Cannot write to a directory")

        node.content = content

    # Display file content
    def cat(self, path):
        node = self.resolve(path)

        if node.node_type != "file":
            raise ValueError("Not a file")

        return node.content

    # List directory contents alphabetically
    def ls(self, path="."):
        node = self.resolve(path)

        if node.node_type != "directory":
            raise ValueError("Not a directory")

        return sorted(node.children.keys())

    # Change current directory
    def cd(self, path):
        node = self.resolve(path)

        if node.node_type != "directory":
            raise ValueError("Not a directory")

        self.cwd = normalize(self.cwd, path)

    # Display current directory
    def pwd(self):
        return self.cwd

    # Remove a file or an empty directory
    def rm(self, path):
        parent, name = self.resolve_parent(path)

        if name not in parent.children:
            raise ValueError("Path does not exist")

        node = parent.children[name]

        if node.node_type == "directory" and node.children:
            raise ValueError("Directory is not empty")

        del parent.children[name]

    # Move or rename a file/directory
    def mv(self, source, destination):
        source_path = normalize(self.cwd, source)
        destination_path = normalize(self.cwd, destination)

        if source_path == "/":
            raise ValueError("Cannot move root directory")

        source_parent, source_name = self.resolve_parent(source_path)

        if source_name not in source_parent.children:
            raise ValueError("Source does not exist")

        source_node = source_parent.children[source_name]

        # If destination is an existing directory,
        # move the source inside that directory.
        try:
            destination_node = self.resolve(destination_path)

            if destination_node.node_type == "directory":
                destination_path = (
                    destination_path.rstrip("/") + "/" + source_name
                )
            else:
                raise ValueError("Destination already exists")

        except ValueError as error:
            if str(error) == "Destination already exists":
                raise

        destination_parent, destination_name = (
            self.resolve_parent(destination_path)
        )

        if destination_name in destination_parent.children:
            raise ValueError("Destination name already exists")

        # Prevent moving a directory into itself or its descendants
        if source_node.node_type == "directory":
            if (
                destination_path == source_path
                or destination_path.startswith(source_path.rstrip("/") + "/")
            ):
                raise ValueError("Cannot move a directory into itself")

        # Move the node without creating a new node
        del source_parent.children[source_name]

        source_node.name = destination_name
        destination_parent.children[destination_name] = source_node
