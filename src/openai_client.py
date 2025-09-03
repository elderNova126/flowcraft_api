from openai import OpenAI

import os
import json
import re
import time
import io
from fastapi.responses import Response

from v2.mermaid import flowchart, sequence, mermaid_response_assistant_prompt, class_diagram, state_diagram, er_diagram, user_journey, gantt, pie_chart, quadrant_chart, requirement_diagram, git_graph, mindmaps, timeline, zenuml, sankey
from supabase_client import insert_diagram

from supabase import create_client, Client
from dotenv import load_dotenv

from logger import log_info

MODEL_TO_USE = "gpt-4-0125-preview"
EMBEDDING_MODEL_TO_USE = "text-embedding-3-small"

#  Chart = 'Chart',
#   FlowChart = 'flowchart',
#   SequenceDiagram = 'sequenceDiagram',
#   ClassDiagram = 'classDiagram',
#   StateDiagram = 'stateDiagram',
#   EntityRelationshipDiagram = 'entityRelationshipDiagram',
#   UserJourney = 'userJourney',
#   Gantt = 'gantt',
#   PieChart = 'pieChart',
#   QuadrantChart = 'quadrantChart',
#   RequirementDiagram = 'requirementDiagram',
#   GitGraph = 'gitGraph',
#   Mindmaps = 'mindmaps',
#   Timeline = 'timeline',
#   ZenUML = 'zenuml',
#   Sankey = 'sankey',


def GenerateDiagram(title, description, type, source: str = None, openai_key: str = None):
    print(
        f"Generating a {type} diagram for the project '{title}'")
    print(f"Environment file path: {os.environ.get('OPENAI_API_KEY')}")

    if openai_key is None:
        openai_key = os.getenv("OPENAI_API_KEY")

    client = OpenAI(
        api_key=openai_key,
    )

    print("Client created successfully, getting the assistant message...")
    assistant_message = ""
    if type == "flowchart":
        assistant_message = flowchart(type)
    elif type == "sequenceDiagram":
        assistant_message = sequence(type)
    elif type == "classDiagram":
        assistant_message = class_diagram(type)
    elif type == "stateDiagram":
        assistant_message = state_diagram(type)
    elif type == "entityRelationshipDiagram":
        assistant_message = er_diagram(type)
    elif type == "userJourney":
        assistant_message = user_journey(type)
    elif type == "gantt":
        assistant_message = gantt(type)
    elif type == "pieChart":
        assistant_message = pie_chart(type)
    elif type == "quadrantChart":
        assistant_message = quadrant_chart(type)
    elif type == "requirementDiagram":
        assistant_message = requirement_diagram(type)
    elif type == "gitgraph":
        assistant_message = git_graph(type)
    elif type == "mindmaps":
        assistant_message = mindmaps(type)
    elif type == "timeline":
        assistant_message = timeline(type)
    elif type == "zenuml":
        assistant_message = zenuml(type)
    elif type == "sankey":
        assistant_message = sankey(type)
    else:
        # Throw an error if the diagram type is not supported
        raise ValueError(f"Diagram type '{type}' is not supported.")

    print("Assistant message created successfully, generating the diagram...")
    user_message = f"Create a {type} diagram for the project '{title}' based on the following details: {description}"
    assistant_message_for_response = mermaid_response_assistant_prompt

    print("Assistant message for response created successfully, sending the completion request...")
    completion = client.chat.completions.create(
        model=MODEL_TO_USE,
        messages=[
            {"role": "system", "content": assistant_message},
            {"role": "assistant", "content": assistant_message_for_response},
            {"role": "user", "content": user_message},
        ],
        response_format={"type": "json_object"},
    )

    print("Completion request sent successfully, getting the generated diagram...")
    mermaid_code = json.loads(completion.choices[0].message.content)["diagram"]
    print(f"Generated Mermaid code: {mermaid_code}")

    difficulty = json.loads(completion.choices[0].message.content)[
        "difficulty"]

    # if the source field is present and is === 'ui' then dont insert the diagram into the database
    if source == 'ui':
        return {"mermaid_code": mermaid_code}

    inserted_diagram = insert_diagram(
        title, description, type, mermaid_code, difficulty)

    print(
        f"Inserted diagram: {inserted_diagram}, returning the generated diagram...")
    return {"mermaid_code": mermaid_code, "inserted_diagram": inserted_diagram}
