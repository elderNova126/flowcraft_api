import os
import json
import uuid
from fastapi import APIRouter, Depends, Request
from dotenv import load_dotenv
from logger import *
from v2.constants import *
from typing import Dict, Any, Optional

from pydantic import BaseModel
from supabase_auth import require_auth, get_user_id
from supabase_client import create_diagram_in_sb, upload_image_to_sb, get_public_diagrams, increment_diagram_views, like_diagrams, saved_diagrams

from v2.ai.ai_client import AIClient 

load_dotenv()

router = APIRouter()

# region Classes
class InfographicRequestBody(BaseModel):
    prompt: str
    type: str
    colorPalette: Optional[str] = "brand colors"
    complexityLevel: Optional[str] = "medium"
    is_public: bool = True


class IllustrationRequestBody(BaseModel):
    prompt: str
    type: str
    colorPalette: Optional[str] = "brand colors"
    complexityLevel: Optional[str] = "medium"
    is_public: bool = True

class LikeDiagramRequest(BaseModel):
    diagram_id: int
    like_status: bool
    
class SaveDiagramRequest(BaseModel):
    diagram_id: int
    save_status: bool
# endregion


# Initialize your AIClient
# ai_client = AIClient(api_key=os.getenv("ANTHROPIC_API_KEY"))
# default_model = os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-20241022")
ai_client = AIClient(api_key=os.getenv("OPENAI_API_KEY"))
default_model = os.getenv("OPENAI_MODEL", "gpt-4o")
default_provider = os.getenv("OPENAI_PROVIDER", "openai")


@router.get("/")
async def read_root():
    return {"status": "FlowCraft V2 API is running"}

# region Infographic
@router.post("/infographic")
async def generate_infographic(
    request: InfographicRequestBody,
    user: Dict[str, Any] = Depends(require_auth)
):
    try:
        user_id = get_user_id(user)
        log_info(f"User {user_id} generating infographic with prompt: {request.prompt}")
        log_info(f"Color palette: {request.colorPalette}, Complexity level: {request.complexityLevel}")

        log_info(f"Generating SVG code for the infographic directly...")

        user_prompt = f"""
            Based on the following description, create a DETAILED infographic:
            ```
            {request.prompt}
            ```

            Use the following parameters:
            - Color Theme: {request.colorPalette}
            - Complexity Level: {request.complexityLevel}

            ## Color Theme
            - {get_color_palettes()[request.colorPalette]}
        """

        log_info("Generating SVG code...")
        response_msg, tokens_used = ai_client.send_message(
            user_prompt=user_prompt,
            system_prompt=INFOGRAPHICS_SYSTEM_PROMPT,
            model=default_model,
            provider=default_provider,  # Specify the provider
            temperature=0.7
        )

        log_info(f"Response received: {response_msg}")

        if isinstance(response_msg, str):
            # Check if the response contains ```json at the start
            if response_msg.startswith("```json"):
                # Remove the ```json part
                response_msg = response_msg[7:]
                # Find the closing ``` and remove it
                closing_index = response_msg.find("```")
                if closing_index != -1:
                    response_msg = response_msg[:closing_index]

            response_msg = json.loads(response_msg)
            log_info(f"Parsed response: {response_msg}")

        code = response_msg.get("code", "")
        title = response_msg.get("title", "")
        if not code:
            raise ValueError("SVG code not found in the response.")
        log_info(f"SVG code generated: {code[:50]}...")

        log_info("Store additional metadata about color palette and complexity")
        metadata = {
            "colorPalette": request.colorPalette,
            "complexityLevel": request.complexityLevel
        }

        diagram_id = create_diagram_in_sb(
            title=title,
            description=request.prompt,
            user_id=user_id,
            diagram_type="infographic",
            content=code,
            tokens_used=tokens_used,
            metadata=metadata,
            is_public=request.is_public
        )
        log_info(f"Diagram created in Supabase with user ID: {user_id} and diagram ID: {diagram_id}")

        return {
            "code": code,
            "user_id": user_id,
            "diagram_id": diagram_id,
            "colorPalette": request.colorPalette,
            "complexityLevel": request.complexityLevel,
            "title": title
        }

    except Exception as e:
        log_error(f"Error generating infographic: {e}")
        return {
            "error": "An error occurred while generating the infographic.",
            "details": str(e)
        }
# @router.post("/infographic")
# async def generate_infographic(
#     request: InfographicRequestBody,
#     user: Dict[str, Any] = Depends(require_auth)
# ):
#     try:
#         user_id = get_user_id(user)
#         log_info(f"User {user_id} generating infographic with prompt: {request.prompt}")
#         log_info(f"Color palette: {request.colorPalette}, Complexity level: {request.complexityLevel}")

#         log_info(f"Generating infographic using DALL-E...")

#         # Create a detailed prompt for DALL-E
#         dalle_prompt = f"""
#             Create an infographic based on the following description:
#             {request.prompt}
            
#             Use a {request.colorPalette} color theme with {get_color_palettes()[request.colorPalette]}.
#             The infographic should be at {request.complexityLevel} complexity level.
#         """

#         log_info("Calling DALL-E to generate infographic...")
#         # Use the generate_dall_e method from AI client
#         b64_response = ai_client.generate_dall_e(
#             prompt=dalle_prompt,
#             model="dall-e-3",
#             size="1024x1024",
#             quality="standard",
#             n=1
#         )

#         # log_info(f"Image Base 64 received: {b64_response}")
        
#         # Generate a title for the infographic using LLM
#         title_prompt = f"Generate a concise title for an infographic about: {request.prompt}"
#         title_response, tokens_used = ai_client.send_message(
#             user_prompt=title_prompt,
#             system_prompt="Create a short, descriptive title for an infographic.",
#             model=default_model,
#             provider=default_provider,
#             temperature=0.7
#         )
        
#         title = title_response.strip()
#         log_info(f"Generated title: {title}")

#         log_info("Store additional metadata about color palette and complexity")
#         metadata = {
#             "colorPalette": request.colorPalette,
#             "complexityLevel": request.complexityLevel,
#             "imageUrl": b64_response
#         }

#         # Save the infographic details to the database
#         diagram_id = create_diagram_in_sb(
#             title=title,
#             description=request.prompt,
#             user_id=user_id,
#             diagram_type="infographic",
#             content=b64_response,
#             tokens_used=tokens_used,
#             metadata=metadata
#         )
#         log_info(f"Diagram created in Supabase with user ID: {user_id} and diagram ID: {diagram_id}")

#         return {
#             "code": b64_response,
#             "user_id": user_id,
#             "diagram_id": diagram_id,
#             "colorPalette": request.colorPalette,
#             "complexityLevel": request.complexityLevel,
#             "title": title
#         }

#     except Exception as e:
#         log_error(f"Error generating infographic: {e}")
#         return {
#             "error": "An error occurred while generating the infographic.",
#             "details": str(e)
#         }

# endregion

# region Illustration
@router.post("/illustration")
async def generate_illustration(
    request: IllustrationRequestBody,
    user: Dict[str, Any] = Depends(require_auth)
):
    try:
        user_id = get_user_id(user)
        log_info(f"User {user_id} generating illustration with prompt: {request.prompt}")
        log_info(f"Color palette: {request.colorPalette}, Complexity level: {request.complexityLevel}")

        # Create the prompt for the illustration
        prompt = f"""
        Create an illustration of: {request.prompt}
        
        Style: Flat Design
        Color Palette: {request.colorPalette} - {get_color_palettes()[request.colorPalette]}
        Complexity Level: {request.complexityLevel}
        """
        
        log_info("Generating illustration using Replicate...")
        
        # Use the new generate_illustration method
        image_bytes = ai_client.generate_illustration(
            prompt=prompt,
            aspect_ratio="4:3",  # You can adjust this as needed
            additional_params={
                "style_preset": "flat-design",  # If the model supports this
                "num_inference_steps": 50  # Higher quality but might take longer
            }
        )
        
        log_info(f"Image generated successfully, size: {len(image_bytes)} bytes")
        
        # Upload the image using our new function
        image_url, storage_path = upload_image_to_sb(image_bytes, user_id)
        
        if not image_url:
            raise ValueError("Failed to upload image to storage.")
            
        log_info(f"Image stored at: {image_url}")
        
        # Store metadata in the database
        metadata = {
            "colorPalette": request.colorPalette,
            "complexityLevel": request.complexityLevel,
            "imageUrl": image_url,
            "storagePath": storage_path
        }

        # Create entry in the database
        diagram_id = create_diagram_in_sb(
            title=request.prompt[:50] + "...",  # Use part of prompt as title
            description=request.prompt,
            user_id=user_id,
            diagram_type="illustration",
            content=image_url,  # Store the URL instead of SVG code
            tokens_used=0,  # No tokens for image generation
            metadata=metadata,
            is_public=request.is_public
        )
        
        log_info(f"Diagram created in Supabase with user ID: {user_id} and diagram ID: {diagram_id}")

        return {
            "image_url": image_url,
            "user_id": user_id,
            "diagram_id": diagram_id,
            "colorPalette": request.colorPalette,
            "complexityLevel": request.complexityLevel,
        }

    except Exception as e:
        log_error(f"Error generating illustration: {e}")
        return {
            "error": "An error occurred while generating the illustration.",
            "details": str(e)
        }
# endregion

# region Diagrams
@router.post("/diagram")
async def generate_diagram(
    request: InfographicRequestBody,
    user: Dict[str, Any] = Depends(require_auth)
):
    try:
        user_id = get_user_id(user)
        log_info(f"User {user_id} generating diagram with prompt: {request.prompt} of type {request.type}")
        log_info(f"Color palette: {request.colorPalette}, Complexity level: {request.complexityLevel}")
        if request.colorPalette.lower().startswith("custom") :
            custom_color = request.colorPalette[-8:-1]
        else:
            custom_color = get_color_palettes()[request.colorPalette]
        # Create the prompt for the diagram
        prompt = f"""
        Create a {request.type} diagram of: {request.prompt}
        
        Style: Flat Design
        Color Palette: {request.colorPalette} - {custom_color}
        Complexity Level: {request.complexityLevel}
        """
        
        log_info("Generating diagram using Mermaid & LLM...")

        system_prompt = get_mermaid_prompt(type=request.type)
        # log_info(f"System prompt: {system_prompt}")

        response_msg, tokens_used = ai_client.send_message(
            user_prompt=prompt,
            system_prompt=system_prompt,
            model=default_model,
            provider=default_provider,  # Specify the provider
            temperature=0.7
        )
        
        log_info(f"Response received: {response_msg}")
        log_info(f"Type of response: {type(response_msg)}")

        # Modified parsing logic
        try:
            if isinstance(response_msg, str):
                # Clean up the response if needed
                # Look for JSON content between triple backticks if that's how it's formatted
                if '```json' in response_msg and '```' in response_msg:
                    # Extract the JSON part
                    json_start = response_msg.find('```json') + 7
                    json_end = response_msg.rfind('```')
                    json_str = response_msg[json_start:json_end].strip()
                    response_msg = json.loads(json_str)
                else:
                    # Try direct parsing
                    response_msg = json.loads(response_msg)
                log_info(f"Parsed response: {response_msg}")
        except json.JSONDecodeError as e:
            log_error(f"JSON parsing error: {e}")
            log_info(f"Raw response that couldn't be parsed: {response_msg}")
            raise ValueError(f"Could not parse response as JSON: {e}")
        
        code = response_msg.get("code", "")
        title = response_msg.get("title", "")
        if not code:
            raise ValueError("SVG code not found in the response.")
        
        log_info(f"SVG code generated: {code[:50]}...")
        log_info("Store additional metadata about color palette and complexity")
        metadata = {
            "colorPalette": request.colorPalette,
            "complexityLevel": request.complexityLevel
        }
        diagram_id = create_diagram_in_sb(
            title=title,
            description=request.prompt,
            user_id=user_id,
            diagram_type="diagram",
            content=code,
            tokens_used=tokens_used,
            metadata=metadata,
            is_public=request.is_public
        )
        log_info(f"Diagram created in Supabase with user ID: {user_id} and diagram ID: {diagram_id}")
        return {
            "code": code,
            "user_id": user_id,
            "diagram_id": diagram_id,
            "colorPalette": request.colorPalette,
            "complexityLevel": request.complexityLevel,
            "title": title
        }
    except Exception as e:
        log_error(f"Error generating diagram: {e}")
        return {
            "error": "An error occurred while generating the diagram.",
            "details": str(e)
        }

@router.get("/public-diagrams")
async def get_public_diagrams_endpoint(request: Request, limit: int = 20):
    """
    Endpoint to get a list of public diagrams
    """
    user_id = request.headers.get("User-Id")  
    return get_public_diagrams(user_id, limit)

@router.post("/public-diagrams-views-increment")
async def increment_diagram_views_endpoint(diagram_ID: str):
    """
    Endpoint to increment the view count of a public diagram
    """
    return increment_diagram_views(diagram_ID)


@router.post("/v2/diagram-likes")
async def like_diagram(request: LikeDiagramRequest):
    """
    Updates the like status of a diagram.
    """
    return like_diagrams(request.diagram_id, request.like_status)  

@router.post("/v2/saved-diagrams")
async def save_diagram(request: SaveDiagramRequest):
    """
    Updates the save status of a diagram.
    """
    return saved_diagrams(request.diagram_id, request.save_status)
      
# endregion