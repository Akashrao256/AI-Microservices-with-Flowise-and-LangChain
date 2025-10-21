from services.llm_service import llm_service
from typing import Dict, List, Optional
import json


class LearningPathService:
    """Service for generating dynamic learning paths"""
    
    def __init__(self):
        try:
            self.llm = llm_service.get_llm()
            print("LearningPathService initialized successfully")
        except RuntimeError as e:
            print(f"Warning: {e}")
            self.llm = None
    
    def generate_learning_path(
        self,
        topic: str,
        skill_level: str = "beginner",
        duration_weeks: int = 4,
        goals: Optional[List[str]] = None
    ) -> Dict:
        """
        Generate a personalized learning path
        
        Args:
            topic: Subject or skill to learn
            skill_level: Current skill level (beginner, intermediate, advanced)
            duration_weeks: Duration in weeks
            goals: Optional list of specific learning goals
        
        Returns:
            Structured learning path
        """
        if self.llm is None:
            raise RuntimeError("LLM not available for learning path generation")
            
        goals_text = "\n".join(f"- {goal}" for goal in (goals or []))
        
        prompt_template = f"""Create a comprehensive learning path for the following:

Topic: {topic}
Current Skill Level: {skill_level}
Duration: {duration_weeks} weeks
Specific Goals:
{goals_text if goals_text else "- General mastery of the topic"}

Please provide a structured learning path in the following JSON format:
{{
    "overview": "Brief overview of the learning journey",
    "prerequisites": ["prerequisite1", "prerequisite2"],
    "weeks": [
        {{
            "week": 1,
            "title": "Week title",
            "objectives": ["objective1", "objective2"],
            "topics": ["topic1", "topic2"],
            "resources": ["resource1", "resource2"],
            "practice_projects": ["project1"],
            "estimated_hours": 10
        }}
    ],
    "milestones": [
        {{
            "week": 2,
            "milestone": "Milestone description",
            "assessment": "How to assess completion"
        }}
    ],
    "final_project": "Description of capstone project",
    "next_steps": ["What to learn next"]
}}

Learning Path:"""
        
        try:
            chain = llm_service.create_chain(
                prompt_template=prompt_template,
                input_variables=[]
            )
            
            response = chain.run({})
            
            # Try to parse as JSON, fallback to structured text
            try:
                # Extract JSON from response if it's wrapped in text
                start_idx = response.find('{')
                end_idx = response.rfind('}') + 1
                if start_idx != -1 and end_idx > start_idx:
                    json_str = response[start_idx:end_idx]
                    learning_path = json.loads(json_str)
                else:
                    learning_path = {"raw_response": response}
            except json.JSONDecodeError:
                learning_path = self._parse_text_response(response)
            
            # Add metadata
            learning_path["metadata"] = {
                "topic": topic,
                "skill_level": skill_level,
                "duration_weeks": duration_weeks,
                "goals": goals or []
            }
            
            return learning_path
        except Exception as e:
            raise RuntimeError(f"Failed to generate learning path: {e}")
    
    def _parse_text_response(self, response: str) -> Dict:
        """Parse text response into structured format"""
        return {
            "overview": response,
            "note": "Response could not be parsed into structured format"
        }
    
    def suggest_resources(
        self,
        topic: str,
        resource_types: Optional[List[str]] = None
    ) -> Dict[str, List[str]]:
        """
        Suggest learning resources for a topic
        
        Args:
            topic: Topic to find resources for
            resource_types: Types of resources (books, courses, videos, articles)
        
        Returns:
            Dictionary of categorized resources
        """
        if self.llm is None:
            raise RuntimeError("LLM not available for resource suggestions")
            
        types = resource_types or ["books", "courses", "videos", "articles", "practice"]
        types_text = ", ".join(types)
        
        prompt_template = f"""Suggest high-quality learning resources for: {topic}

Please provide recommendations for the following categories: {types_text}

Format your response as a structured list with categories and specific recommendations.

Resources:"""
        
        try:
            chain = llm_service.create_chain(
                prompt_template=prompt_template,
                input_variables=[]
            )
            
            response = chain.run({})
            
            return {
                "topic": topic,
                "resources": response,
                "resource_types": types
            }
        except Exception as e:
            raise RuntimeError(f"Failed to suggest resources: {e}")
    
    def assess_progress(
        self,
        topic: str,
        completed_items: List[str],
        current_week: int,
        total_weeks: int
    ) -> Dict:
        """
        Assess learning progress and provide recommendations
        
        Args:
            topic: Learning topic
            completed_items: List of completed learning items
            current_week: Current week number
            total_weeks: Total weeks in the plan
        
        Returns:
            Progress assessment and recommendations
        """
        if self.llm is None:
            raise RuntimeError("LLM not available for progress assessment")
            
        completed_text = "\n".join(f"- {item}" for item in completed_items)
        
        prompt_template = f"""Assess the learning progress for the following:

Topic: {topic}
Current Week: {current_week} of {total_weeks}
Completed Items:
{completed_text}

Please provide:
1. Progress assessment (on track, ahead, behind)
2. Strengths demonstrated
3. Areas needing more focus
4. Recommendations for next steps
5. Motivational feedback

Assessment:"""
        
        try:
            chain = llm_service.create_chain(
                prompt_template=prompt_template,
                input_variables=[]
            )
            
            response = chain.run({})
            
            progress_percentage = (current_week / total_weeks) * 100
            
            return {
                "topic": topic,
                "progress_percentage": round(progress_percentage, 1),
                "current_week": current_week,
                "total_weeks": total_weeks,
                "completed_items_count": len(completed_items),
                "assessment": response
            }
        except Exception as e:
            raise RuntimeError(f"Failed to assess progress: {e}")
    
    def generate_quiz(
        self,
        topic: str,
        difficulty: str = "medium",
        num_questions: int = 5
    ) -> Dict:
        """
        Generate a quiz for a topic
        
        Args:
            topic: Topic to quiz on
            difficulty: Difficulty level (easy, medium, hard)
            num_questions: Number of questions
        
        Returns:
            Quiz with questions and answers
        """
        if self.llm is None:
            raise RuntimeError("LLM not available for quiz generation")
            
        prompt_template = f"""Create a {difficulty} difficulty quiz on: {topic}

Generate {num_questions} multiple-choice questions with 4 options each.

Format each question as:
Q[number]: [Question text]
A) [Option A]
B) [Option B]
C) [Option C]
D) [Option D]
Correct Answer: [Letter]
Explanation: [Brief explanation]

Quiz:"""
        
        try:
            chain = llm_service.create_chain(
                prompt_template=prompt_template,
                input_variables=[]
            )
            
            response = chain.run({})
            
            return {
                "topic": topic,
                "difficulty": difficulty,
                "num_questions": num_questions,
                "quiz": response
            }
        except Exception as e:
            raise RuntimeError(f"Failed to generate quiz: {e}")


# Global learning path service instance
learning_path_service = LearningPathService()
