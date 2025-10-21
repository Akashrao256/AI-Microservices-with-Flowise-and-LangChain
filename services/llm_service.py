from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from config import settings
from typing import Optional
import time


class LLMService:
    """Service for managing LLM interactions"""
    
    def __init__(self):
        self.llm = None
        self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize the Ollama LLM with error handling"""
        try:
            print(f"Using local Ollama model: {settings.ollama_model}")
            self.llm = Ollama(
                base_url=settings.ollama_base_url,
                model=settings.ollama_model,
                temperature=0.7
            )
            # Test the connection
            print("Testing Ollama connection...")
            # Simple test to ensure Ollama is responding
            test_prompt = "Hello"
            response = self.llm.invoke(test_prompt)
            print(f"Ollama test successful: {response[:50]}...")
        except Exception as e:
            print(f"Warning: Could not initialize Ollama LLM: {e}")
            print("LLM service will be unavailable. Please ensure Ollama is running.")
            self.llm = None
    
    def get_llm(self):
        """Get the initialized LLM instance"""
        if self.llm is None:
            raise RuntimeError("LLM not initialized. Please check Ollama connection.")
        return self.llm
    
    def create_chain(self, prompt_template: str, input_variables: list):
        """Create a LangChain chain with the given prompt template"""
        if self.llm is None:
            raise RuntimeError("LLM not available for chain creation.")
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=input_variables
        )
        return LLMChain(llm=self.llm, prompt=prompt)


# Global LLM service instance
llm_service = LLMService()
