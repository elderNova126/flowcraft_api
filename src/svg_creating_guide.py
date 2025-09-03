import requests
import json
import time
from typing import Dict, List, Optional, Tuple, Any
import logging
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SVGGenerator:
    """
    A two-stage approach to generating SVG infographics/illustrations using LLMs.
    Stage 1: Comprehensive visual planning
    Stage 2: SVG implementation
    """
    
    def __init__(self, 
                api_key: str = None, 
                api_provider: str = "anthropic",
                model: str = "claude-3-opus-20240229",
                temperature: float = 0.7):
        """
        Initialize the SVG generator.
        
        Args:
            api_key: API key for the LLM provider
            api_provider: 'anthropic' or 'openai'
            model: Model to use
            temperature: Creativity parameter (0.0-1.0)
        """
        self.api_key = api_key or os.getenv(f"{api_provider.upper()}_API_KEY")
        if not self.api_key:
            raise ValueError(f"No API key provided. Set {api_provider.upper()}_API_KEY environment variable or pass api_key parameter.")
        
        self.api_provider = api_provider
        self.model = model
        self.temperature = temperature
        self.conversation_history = []
        
    def _call_llm_api(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """
        Call the LLM API with the given prompt.
        
        Args:
            prompt: The prompt to send to the LLM
            system_prompt: Optional system prompt to guide the LLM
            
        Returns:
            The LLM's response
        """
        if self.api_provider == "anthropic":
            return self._call_anthropic_api(prompt, system_prompt)
        elif self.api_provider == "openai":
            return self._call_openai_api(prompt, system_prompt)
        else:
            raise ValueError(f"Unsupported API provider: {self.api_provider}")
    
    def _call_anthropic_api(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Call Anthropic's Claude API"""
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }
        
        messages = self.conversation_history + [{"role": "user", "content": prompt}]
        
        data = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
            "max_tokens": 4096
        }
        
        if system_prompt:
            data["system"] = system_prompt
            
        response = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers=headers,
            json=data
        )
        
        if response.status_code != 200:
            logger.error(f"API call failed: {response.status_code} - {response.text}")
            raise Exception(f"API call failed: {response.status_code} - {response.text}")
            
        result = response.json()
        content = result["content"][0]["text"]
        
        # Update conversation history
        self.conversation_history.append({"role": "user", "content": prompt})
        self.conversation_history.append({"role": "assistant", "content": content})
        
        return content
    
    def _call_openai_api(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Call OpenAI API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        messages = self.conversation_history + [{"role": "user", "content": prompt}]
        
        if system_prompt:
            messages.insert(0, {"role": "system", "content": system_prompt})
            
        data = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
            "max_tokens": 4096
        }
            
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers=headers,
            json=data
        )
        
        if response.status_code != 200:
            logger.error(f"API call failed: {response.status_code} - {response.text}")
            raise Exception(f"API call failed: {response.status_code} - {response.text}")
            
        result = response.json()
        content = result["choices"][0]["message"]["content"]
        
        # Update conversation history
        self.conversation_history.append({"role": "user", "content": prompt})
        self.conversation_history.append({"role": "assistant", "content": content})
        
        return content
    
    def _extract_svg(self, response: str) -> str:
        """Extract SVG code from the LLM response"""
        start_marker = "<svg"
        end_marker = "</svg>"
        
        start_index = response.find(start_marker)
        end_index = response.find(end_marker)
        
        if start_index == -1 or end_index == -1:
            logger.warning("No SVG found in response")
            return ""
            
        return response[start_index:end_index + len(end_marker)]
    
    def generate_svg(self, user_description: str) -> Dict[str, Any]:
        """
        Generate an SVG using the two-stage approach.
        
        Args:
            user_description: User's description of the desired infographic/illustration
            
        Returns:
            Dictionary containing the final SVG and intermediate results
        """
        # Reset conversation history for a new generation
        self.conversation_history = []
        
        # Store all results
        results = {
            "user_description": user_description,
            "stages": {}
        }
        
        # Stage 1: Comprehensive Visual Planning
        stage1_prompt = f"""
        Create an SVG infographic design plan based on this description:
        
        "{user_description}"
        
        Please provide a comprehensive visual plan for this SVG that includes:
        
        1. Overall concept and purpose
           - Key information/data points to visualize
           - Target audience and communication goals
        
        2. Detailed visual specifications
           - Dimensions and viewBox settings (e.g., 800x600)
           - Precise layout with element positioning and proportions
           - Complete color palette with exact hex codes
           - Typography details (font families, sizes, weights)
           - Specific visual elements (icons, charts, illustrations)
        
        3. Content details
           - Exact headings and subheadings
           - Body text content
           - Data points for any charts/graphs
           - Labels and annotations
        
        Be extremely specific with dimensions, colors, positioning, and content.
        This plan will be used directly to create the SVG code in the next stage.
        """
        
        stage1_system = """
        You are an expert visual designer and information architect. Your task is to create 
        a comprehensive visual plan for an SVG infographic/illustration. Be extremely detailed 
        and specific about all visual and content aspects, including exact dimensions, colors, 
        positions, and text. Your plan should be detailed enough that it can be directly 
        translated into SVG code without requiring additional design decisions.
        """
        
        logger.info("Stage 1: Comprehensive Visual Planning")
        stage1_response = self._call_llm_api(stage1_prompt, stage1_system)
        results["stages"]["visual_plan"] = stage1_response
        
        # Stage 2: SVG Implementation
        stage2_prompt = f"""
        Based on this comprehensive visual plan:
        
        {stage1_response}
        
        Create the complete SVG code implementation. I need:
        
        1. Proper SVG structure with the specified viewBox dimensions
        2. All visual elements (shapes, paths, text, etc.) as detailed in the plan
        3. Exact styling using the specified colors, fonts, and visual treatments
        4. Proper organization with groups, layers, or IDs as needed
        5. Accessibility attributes where appropriate
        
        Please provide only the complete, production-ready SVG code between <svg> and </svg> tags.
        Ensure the code is clean, optimized, and accurately implements all aspects of the visual plan.
        """
        
        stage2_system = """
        You are an expert SVG developer. Your task is to create clean, efficient, and accurate 
        SVG code based on a detailed visual plan. Focus on precisely implementing the specified 
        design while ensuring the code is well-structured and optimized. The resulting SVG should 
        be production-ready and not require further refinement.
        """
        
        logger.info("Stage 2: SVG Implementation")
        stage2_response = self._call_llm_api(stage2_prompt, stage2_system)
        final_svg = self._extract_svg(stage2_response)
        results["stages"]["final_svg"] = final_svg
        results["final_svg"] = final_svg
        
        logger.info("SVG generation completed successfully")
        return results

# Example usage
if __name__ == "__main__":
    generator = SVGGenerator()
    
    # Example user description
    user_description = "Create an infographic showing the impact of climate change on polar bears and their habitat."
    
    # Generate SVG
    result = generator.generate_svg(user_description)
    
    # Save the final SVG to a file
    with open("final_infographic.svg", "w", encoding="utf-8") as f:
        f.write(result["final_svg"])
    
    print("SVG generation completed. Final SVG saved to 'final_infographic.svg'")
    
    # Optionally, save all stages for review
    with open("generation_process.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    
    print("Complete generation process saved to 'generation_process.json'")