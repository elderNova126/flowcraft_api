from pydantic import BaseModel

# Body for the POST request to generate a diagram
class GenerateDiagramBody(BaseModel):
    type: str
    title: str
    description: str
    # optional field called source
    source: str = None


class StartUpCostsBody(BaseModel):
    startupIdea: str

class FeedbackBody(BaseModel):
    feedback: str
    newFeatures: str
    followUp: bool
    email: str


# region CoAuthor Request Bodies
class CoAuthorGeneratePaperBody(BaseModel):
    title: str
    description: str
    type: str

class TryonRequest(BaseModel):
    garment_description: str
    use_auto_mask: bool
    use_auto_crop: bool
    denoise_steps: int
    seed: int