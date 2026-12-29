class Node:
    def __init__(self, name, node_type):
        self.name = name
        self.node_type = node_type

        self.children = {}  # Directory nodes use this dictionary
        self.content = ""   # nodes use to store content
