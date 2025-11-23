"""Process unstructured notes using Gemini AI"""

import os
from typing import Dict, List
import google.generativeai as genai
from dotenv import load_dotenv
import yaml
import json


class GeminiProcessor:
    """Uses Gemini AI to extract structured data from unstructured notes"""
    
    def __init__(self, config_path: str = "config.yaml"):
        """Initialize Gemini with API key and configuration"""
        load_dotenv()
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found in environment variables.\n"
                "Please create a .env file with your API key."
            )
        
        genai.configure(api_key=api_key)
        
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        
        self.model = genai.GenerativeModel(
            model_name=self.config['gemini']['model'],
            generation_config={
                "temperature": self.config['gemini']['temperature'],
            }
        )
        
        self.categories = self.config['report']['categories']
    
    def extract_structured_data(self, notes_content: str, period: str = "month") -> Dict:
        """
        Extract structured data from unstructured notes
        
        Args:
            notes_content: Raw text content from journal entries
            period: Time period for the report (e.g., "month", "week")
            
        Returns:
            Dictionary with extracted and categorized information
        """
        prompt = self._build_extraction_prompt(notes_content, period)
        
        try:
            response = self.model.generate_content(prompt)
            result = self._parse_response(response.text)
            return result
        except Exception as e:
            print(f"Error processing with Gemini: {e}")
            return self._empty_structure()
    
    def _build_extraction_prompt(self, content: str, period: str) -> str:
        """Build the prompt for Gemini to extract structured data"""
        categories_list = "\n".join([f"- {cat}" for cat in self.categories])
        
        prompt = f"""You are analyzing work journal entries for a {period}ly report.

Extract and categorize information from these unstructured notes into the following categories:
{categories_list}

Notes content:
{content}

Please provide a structured JSON response with the following format:
{{
  "period": "{period}",
  "summary": "A brief 2-3 sentence overview of the period",
  "tasks_completed": [
    {{"description": "task description", "impact": "high/medium/low"}}
  ],
  "wins": [
    {{"achievement": "what was accomplished", "significance": "why it matters"}}
  ],
  "projects": [
    {{"name": "project name", "status": "in-progress/completed/started", "key_updates": "main progress"}}
  ],
  "meetings": [
    {{"topic": "meeting subject", "key_outcomes": "important decisions or actions"}}
  ],
  "learnings": [
    {{"insight": "what was learned", "application": "how it can be applied"}}
  ],
  "challenges": [
    {{"issue": "challenge faced", "resolution": "how it was addressed or current status"}}
  ],
  "goals": [
    {{"objective": "goal or target", "progress": "current status"}}
  ],
  "metrics": {{
    "total_tasks": 0,
    "high_impact_wins": 0,
    "active_projects": 0
  }}
}}

Extract real data from the notes. If a category has no relevant information, use an empty array [].
Focus on concrete accomplishments, specific details, and measurable outcomes.
"""
        return prompt
    
    def _parse_response(self, response_text: str) -> Dict:
        """Parse Gemini's response into structured data"""
        try:
            # Remove markdown code blocks if present
            if "```json" in response_text:
                response_text = response_text.split("```json")[1].split("```")[0]
            elif "```" in response_text:
                response_text = response_text.split("```")[1].split("```")[0]
            
            data = json.loads(response_text.strip())
            return data
        except json.JSONDecodeError as e:
            print(f"Failed to parse JSON response: {e}")
            print(f"Response was: {response_text[:200]}...")
            return self._empty_structure()
    
    def _empty_structure(self) -> Dict:
        """Return an empty structure when processing fails"""
        return {
            "period": "unknown",
            "summary": "No data could be extracted from the notes.",
            "tasks_completed": [],
            "wins": [],
            "projects": [],
            "meetings": [],
            "learnings": [],
            "challenges": [],
            "goals": [],
            "metrics": {
                "total_tasks": 0,
                "high_impact_wins": 0,
                "active_projects": 0
            }
        }


if __name__ == "__main__":
    # Test the processor
    processor = GeminiProcessor()
    
    test_notes = """
    Today shipped the new authentication feature. Meeting with client went really well.
    Fixed bug in payment processing. Started learning about microservices architecture.
    Team sync at 2pm - discussed Q1 roadmap.
    """
    
    result = processor.extract_structured_data(test_notes, "week")
    print(json.dumps(result, indent=2))
