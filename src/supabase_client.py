import os
import uuid
from typing import Optional
from supabase import create_client, Client
from logger import log_info
from fastapi import HTTPException, status

def initialize_supabase_admin() -> Client:
    """
    Creates and returns a Supabase client.
    
    Returns:
        Client: A Supabase client instance
    """
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")
    
    if not url or not key:
        raise ValueError("SUPABASE_URL and SUPABASE_PRIVATE_KEY must be set in environment variables")

    client = create_client(url, key)

    return client

def insert_diagram(title: str, description: str, type: str, mermaid_code: str, difficulty: str):
    log_info(f"Inserting diagram with title: {title}")
    supabase = initialize_supabase_admin()
    response = supabase.table("diagrams_from_api").insert(
        [
            {
                "title": title,
                "description": "",
                "type": type,
                "mermaid_code": mermaid_code,
                "difficulty": difficulty,
            }
        ]
    ).execute()

    log_info(f"Inserted diagram with title: {title}")
    print(response)

    return response

def get_diagram(diagram_id: int):
    """
    Retrieves a diagram from Supabase by ID.
    
    Args:
        diagram_id (int): The ID of the diagram to retrieve
        
    Returns:
        The diagram data if found, None otherwise
    """
    supabase = initialize_supabase_admin()
    
    try:
        response = supabase.table("diagrams").select("*").eq("id", diagram_id).execute()
        
        if not response.data:
            log_info(f"Diagram with ID {diagram_id} not found")
            return None
            
        return response.data[0]
    except Exception as e:
        log_info(f"Error retrieving diagram with ID {diagram_id}: {str(e)}")
        return None
    
def get_public_diagrams(user_Id, limit: int = 20):
    """
    Retrieves a list of public diagrams from Supabase.
    
    Args:
        limit (int): Maximum number of diagrams to return
        
    Returns:
        List of public diagrams, empty list if none found or error occurs
    """
    print("User ID:", user_Id)
    supabase = initialize_supabase_admin()
    
    try:
        response = supabase.table("diagrams") \
                         .select("*") \
                         .eq("private", False) \
                         .order("created_at", desc=True) \
                         .execute()
                        #  .limit(limit) \
        if user_Id:
            response_likes = supabase.table("diagram_likes") \
                .select("diagram_id") \
                .eq("user_id", user_Id) \
                .execute()

            response_saves = supabase.table("diagram_saves") \
                .select("diagram_id") \
                .eq("user_id", user_Id) \
                .execute()
        else:
            response_likes, response_saves = [], []
                                 
        diagrams = response.data
        user_likes = [item['diagram_id'] for item in response_likes.data]
        user_saves = [item['diagram_id'] for item in response_saves.data]

        # Filter and format the data
        formatted_diagrams = []
        for diagram in diagrams:
            if diagram.get('data') and isinstance(diagram['data'], str) and (diagram['data'].strip().startswith('<svg') or diagram['data'].strip().startswith('```mermaid')):
                formatted_diagrams.append({
                    "id": diagram['id'],
                    "title": diagram['title'],
                    "data": diagram['data'],
                    "description": diagram['description'],
                    "views": diagram['views'],
                    "likes": diagram['likes'],
                    "is_like": diagram['id'] in user_likes,
                    "is_save": diagram['id'] in user_saves,
                    "type": diagram['type'],
                    "created_at": diagram['created_at'],
                    "is_public": not diagram['private']
                })
        
        return formatted_diagrams
        
    except Exception as e:
        log_info(f"Error retrieving public diagrams: {str(e)}")
        return []
def increment_diagram_views(diagram_id: str):
    """
    Increments the view count of a diagram in Supabase using a select-then-update approach.
    
    Args:
        diagram_id (str): The ID of the diagram to increment views for
        
    Returns:
        dict: Success message and updated view count
        raises HTTPException on errors
    """
    supabase = initialize_supabase_admin()
    
    try:
        # First get the current view count
        current = supabase.table('diagrams').select('views').eq('id', diagram_id).execute()

        if not current.data:
            log_info(f"Diagram not found: {diagram_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Diagram not found"
            )

        current_views = current.data[0]['views'] or 0  # Handle None case
        
        # Then update with incremented value
        response = supabase.table('diagrams') \
                         .update({'views': current_views + 1}) \
                         .eq('id', diagram_id) \
                         .execute()

        return {
            "message": "View count incremented successfully",
            "new_view_count": current_views + 1,
            "status_code": 200
        }
        
    except HTTPException:
        raise  # Re-raise HTTP exceptions
    except Exception as e:
        log_info(f"Error incrementing views for diagram {diagram_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

def like_diagrams(diagram_id: str, user_id: str):

    try:
        # Retrieve diagram from the database to check if it exists
        supabase = initialize_supabase_admin()
        diagram = supabase.table("diagrams").select("id").eq("id", diagram_id).execute()

        if not diagram.data:
            raise HTTPException(status_code=404, detail="Diagram not found")

        # Check if the like status already exists in the diagram_likes table
        existing_like = supabase.table("diagram_likes") \
            .select("id") \
            .eq("diagram_id", diagram_id) \
            .eq("user_id", user_id) \
            .execute()

        if existing_like.data:
            # Update the like status if it already exists
            supabase.table("diagram_likes").update({"like_status": like_status}) \
                .eq("diagram_id", diagram_id).execute()
        else:
            # Insert new like status if it doesn't exist
            supabase.table("diagram_likes").insert({
                "diagram_id": diagram_id,
                "like_status": like_status
            }).execute()

        return {"message": "Like status updated successfully"}

    except Exception as e:
        log_info(f"Error updating like status: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

def saved_diagrams(diagram_id: int, save_status: bool):

    try:
        # Retrieve diagram from the database to check if it exists
        supabase = initialize_supabase_admin()
        diagram = supabase.table("diagrams").select("id").eq("id", diagram_id).execute()

        if not diagram.data:
            raise HTTPException(status_code=404, detail="Diagram not found")

        # Check if the save status already exists in the diagram_saves table
        existing_save = supabase.table("diagram_saves") \
            .select("id") \
            .eq("diagram_id", diagram_id) \
            .execute()

        if existing_save.data:
            # Update the save status if it already exists
            supabase.table("diagram_saves").update({"save_status": save_status}) \
                .eq("diagram_id", diagram_id).execute()
        else:
            # Insert new save status if it doesn't exist
            supabase.table("diagram_saves").insert({
                "diagram_id": diagram_id,
                "save_status": save_status
            }).execute()

        return {"message": "Save status updated successfully"}

    except Exception as e:
        log_info(f"Error updating save status: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")      
def insert_feedback(feedback: str, new_features: str, follow_up: bool, email: Optional[str] = None, user_id: Optional[str] = None):
    """
    Inserts user feedback into Supabase.
    
    Args:
        feedback (str): The feedback text
        new_features (str): Requested new features
        follow_up (bool): Whether to follow up with the user
        email (Optional[str]): The user's email for follow-up
        user_id (Optional[str]): The authenticated user's ID
    """
    supabase = initialize_supabase_admin()
    
    try:
        # Prepare feedback data
        feedback_data = {
            "feedback": feedback,
            "new_features": new_features,
            "follow_up": follow_up,
            "email": email
        }
        
        # Add user_id if provided
        if user_id:
            feedback_data["user_id"] = user_id
        
        # Insert into the feedback table
        response = supabase.table("feedback").insert(feedback_data).execute()
        
        log_info(f"Feedback inserted successfully: {response.data}")
        return response.data
    except Exception as e:
        log_info(f"Error inserting feedback: {str(e)}")
        return None

def get_user_diagrams(user_id: str):
    """
    Retrieves all diagrams belonging to a user.
    
    Args:
        user_id (str): The ID of the user
        
    Returns:
        A list of diagrams belonging to the user
    """
    supabase = initialize_supabase_admin()
    
    try:
        response = supabase.table("diagrams").select("*").eq("user_id", user_id).execute()
        return response.data
    except Exception as e:
        log_info(f"Error retrieving diagrams for user {user_id}: {str(e)}")
        return []

def create_diagram_in_sb(
    title: str,
    description: str,
    diagram_type: str,
    content: str,
    user_id: str,
    tokens_used: Optional[int] = None,
    metadata: Optional[dict] = None,
    is_public: bool = True  # <-- Add is_public parameter
):
    sb_admin_client = initialize_supabase_admin()
    
    try:
        diagram_data = {
            "title": title,
            "description": description,
            "type": diagram_type,
            "data": content,
            "user_id": user_id,
            "tokens_used": tokens_used if tokens_used else 0,
            "private": not is_public  # <-- Include is_public in insert
        }

        # Optionally add metadata if provided
        # if metadata:
        #     diagram_data["metadata"] = metadata
        response = sb_admin_client.table("diagrams").insert(diagram_data).execute()

        diagram_id = response.data[0]["id"] if response.data else None
        if diagram_id:
            log_info(f"Diagram created with ID: {diagram_id}")
        else:
            log_info("Diagram creation failed, no ID returned")
        
        return diagram_id
    except Exception as e:
        log_info(f"Error creating diagram: {str(e)}")
        return None

def upload_image_to_sb(image_bytes: bytes, user_id: str, file_extension: str = "png") -> tuple:
    """
    Uploads an image to Supabase Storage and returns the URL and path.
    
    Args:
        image_bytes (bytes): The binary data of the image
        user_id (str): The user ID to include in the storage path
        file_extension (str): The file extension (default: png)
        
    Returns:
        tuple: (image_url, storage_path) if successful, (None, None) if failed
    """
    
    sb_admin_client = initialize_supabase_admin()
    
    try:
        # Generate a unique filename
        filename = f"illustration_{uuid.uuid4()}.{file_extension}"
        
        # Create storage path
        storage_path = f"illustrations/{user_id}/{filename}"
        
        # Upload to Supabase Storage
        storage_response = sb_admin_client.storage.from_("images").upload(
            storage_path,
            image_bytes,
            {"content-type": f"image/{file_extension}"}
        )
        
        # Get the public URL
        image_url = sb_admin_client.storage.from_("images").get_public_url(storage_path)
        
        log_info(f"Image uploaded to Supabase Storage: {image_url}")
        return image_url, storage_path
        
    except Exception as e:
        log_info(f"Error uploading image to Supabase Storage: {str(e)}")
        return None, None