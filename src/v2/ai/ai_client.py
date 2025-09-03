import os
from typing import Dict, List, Optional, Union, Any, Tuple
from litellm import completion
import replicate
from logger import *
from openai import OpenAI
import requests
import base64

def get_image_base64_from_url(image_url):
    # Fetch the image from the URL
    response = requests.get(image_url)
    
    # Check if the request was successful
    if response.status_code == 200:
        # Convert the image content to base64
        image_base64 = base64.b64encode(response.content).decode('utf-8')
        return image_base64
    else:
        return f"Failed to fetch image: Status code {response.status_code}"


class AIClient:
    """
    A client for interacting with various AI models using LiteLLM.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the AI client.
        
        Args:
            api_key: Optional API key. If not provided, it will use the relevant
                     environment variables based on the provider selected.
        """
        self.api_key = api_key

    def generate_illustration(
        self,
        prompt: str,
        model: str = "ideogram-ai/ideogram-v2a-turbo",
        aspect_ratio: str = "1:1",
        additional_params: Optional[Dict[str, Any]] = None
    ) -> bytes:
        """
        Generate an illustration using Replicate's text-to-image models.
        
        Args:
            prompt: The text description of the image to generate
            model: The Replicate model to use (default: "ideogram-ai/ideogram-v2a-turbo")
            aspect_ratio: The aspect ratio of the generated image (default: "1:1")
            additional_params: Any additional parameters to pass to the model
            
        Returns:
            The generated image as bytes that can be written to a file
        """
        try:
            
            # Prepare parameters
            input_params = {
                "prompt": prompt,
                "aspect_ratio": aspect_ratio
            }
            
            # Add any additional parameters
            if additional_params:
                input_params.update(additional_params)
                
            # Run the model
            output = replicate.run(
                model,
                input=input_params,
            )
            
            # Return the image as bytes
            return output.read()
            
        except Exception as e:
            raise Exception(f"Error generating illustration: {str(e)}")
    
    def send_message(
        self,
        user_prompt: str,
        system_prompt: str = "You are a helpful AI assistant.",
        model: str = "gpt-4o",
        provider: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        stream: bool = False,
        additional_params: Optional[Dict[str, Any]] = None
    ) -> Union[Tuple[str, int], Dict[str, Any]]:
        """
        Send a message to an AI model and get a response.
        
        Args:
            user_prompt: The user's message or question
            system_prompt: Instructions for the AI system
            model: The model to use (e.g., "gpt-3.5-turbo", "claude-2")
            provider: The provider (e.g., "openai", "anthropic"). If None, will be inferred from model.
            temperature: Controls randomness. Higher values (e.g., 0.8) make output more random,
                         lower values (e.g., 0.2) make it more deterministic.
            max_tokens: Maximum tokens to generate. If None, the model default is used.
            stream: Whether to stream the response.
            additional_params: Any additional parameters to pass to the model.
            
        Returns:
            A tuple containing the AI's response text and the total tokens used,
            or the full response object if stream is True.
        """
        # Set the model name with provider if specified
        model_name = model
        if provider:
            model_name = f"{provider}/{model}"
            
        # Prepare the messages
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        # Prepare parameters
        params = {
            "model": model_name,
            "messages": messages,
            "temperature": temperature,
        }
        
        # Add optional parameters
        if max_tokens:
            params["max_tokens"] = max_tokens
        if self.api_key:
            params["api_key"] = self.api_key
        if stream:
            params["stream"] = True
        if additional_params:
            params.update(additional_params)
            
        # Make the request
        try:
            response = completion(**params)
            
            # Return the full response if streaming
            if stream:
                return response
            
            # Extract the response content and token usage
            response_message = response.choices[0].message.content
            total_tokens = response.usage.total_tokens
            
            return response_message, total_tokens
                
        except Exception as e:
            raise Exception(f"Error making AI request: {str(e)}")
    
    def generate_dall_e(
        self,
        prompt: str,
        model: str = "dall-e-3",
        size: str = "1024x1024",
        quality: str = "standard",
        n: int = 1,
        additional_params: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Generate an image using OpenAI's DALL-E.
        
        Args:
            prompt: The text description of the image to generate
            model: The model to use (default: "dall-e-3")
            size: The size of the generated image (default: "1024x1024")
            quality: The quality of the image (default: "standard")
            n: Number of images to generate (default: 1)
            additional_params: Any additional parameters to pass to the model
            
        Returns:
            The URL of the generated image
        """
        try:
            
            # Initialize client
            client = OpenAI(api_key=self.api_key)
            
            # Prepare parameters
            input_params = {
                "model": model,
                "prompt": prompt,
                "size": size,
                "quality": quality,
                "n": n
            }
            
            # Add any additional parameters
            if additional_params:
                input_params.update(additional_params)
                
            # Generate the image
            response = client.images.generate(**input_params)
            
            image_url = response.data[0].url

            # Get the base64 image data from the URL
            image_data = get_image_base64_from_url(image_url)

            # Return the base64 image data
            return image_data
            
        except Exception as e:
            raise Exception(f"Error generating DALL-E image: {str(e)}")