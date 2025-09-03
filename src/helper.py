import random
import string

available_diagrams = [
    "flowchart",
    "sequence",
    "class",
    "state",
    "entity",
    "userjourney",
    "gantt",
    "pie",
    "quadrant",
    "requirement",
    "gitgraph",
    "c4",
    "mindmaps",
    "timeline",
    "zenuml",
    "sankey",
]


def getAssistantMessageForDiagram(title: str, description: str, type: str):
    # have a switch case for the type of diagram
    if type == "flowchart":
        return "I have generated a flowchart for you."


def get_random_alphanumeric_string(length):
    letters_and_digits = string.ascii_letters + string.digits
    result_str = ''.join((random.choice(letters_and_digits)
                         for i in range(length)))
    return result_str
