import io
from typing import Optional
from tkinter import Image
from fastapi import FastAPI, File, Form, UploadFile, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from helper import available_diagrams
from request_bodies import GenerateDiagramBody, StartUpCostsBody, FeedbackBody
from supabase_client import get_diagram, insert_feedback
from tools_endpoints import GetStartupCosts
from openai_client import GenerateDiagram

from logger import log_info
from v2.main import router as v2_router


ORIGINS = [
    "http://localhost:3000",
    "https://flowcraft.app",
    "https://www.flowcraft.app",
]

app = FastAPI(
    title="FlowCraft API",
    description="FlowCraft is a Text to Diagram tool that generates diagrams and charts based on text descriptions.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the environment variables from the s.env file
load_dotenv()


@app.get("/")
def read_root():
    log_info("Root endpoint accessed.")
    return {"Hello": "World"}

app.include_router(v2_router, prefix="/v2")

# Diagram Endpoints

@app.get("/diagrams")
def read_diagrams():
    log_info("Diagrams endpoint accessed.")
    return {"diagrams": available_diagrams}


@app.post("/diagrams/generate")
async def generate_diagram(
    body: GenerateDiagramBody,
    x_openai_key: Optional[str] = Header(None, alias="X-OpenAI-Key")
):
    # Validate API key if not from UI
    if body.source != 'ui':
        if not x_openai_key or not x_openai_key.startswith('sk-'):
            raise HTTPException(
                status_code=400,
                detail="Invalid OpenAI API key format"
            )

    # Generate diagram (same logic for both cases)
    log_info(f"Generating a {body.type} diagram for the project '{body.title}'")
    diagram = GenerateDiagram(
        body.title,
        body.description,
        body.type,
        body.source,
        openai_key=x_openai_key
    )
    return {"response": diagram}


# Feedback Endpoints

@app.post("/feedback")
def submit_feedback(feedback: FeedbackBody):
    log_info(f"Feedback received: {feedback.feedback}")
    insert_feedback(feedback.feedback, feedback.newFeatures,
                    feedback.followUp, feedback.email)
    return {"response": "Feedback received."}

# Supabase Endpoints #


@app.get("/supabase/diagram/{diagram_id}")
def get_diagram_from_supabase(diagram_id: int):
    log_info(f"Getting diagram with ID: {diagram_id}")
    diagram = get_diagram(diagram_id)
    return {"response": diagram}

# Tools Endpoints #


@app.post("/tools/startup-costs")
def get_startup_costs(body: StartUpCostsBody):
    log_info(f"Getting startup costs for the startup idea: {body.startupIdea}")
    startup_costs = GetStartupCosts(body.startupIdea)
    return {"response": startup_costs}
