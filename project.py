from dataclasses import dataclass


@dataclass
class Project:
    """Class for keeping track of a project. This includes project name and time."""

    name: str
    time: str
