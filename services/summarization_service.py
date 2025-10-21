from langchain.chains.summarize import load_summarize_chain
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.docstore.document import Document
from services.llm_service import llm_service
from typing import List, Dict


class SummarizationService:
    """Service for text summarization"""
    
    def __init__(self):
        try:
            self.llm = llm_service.get_llm()
            self.text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=4000,
                chunk_overlap=200
            )
            print("SummarizationService initialized successfully")
        except RuntimeError as e:
            print(f"Warning: {e}")
            self.llm = None
            self.text_splitter = None
    
    def summarize_text(self, text: str, summary_type: str = "concise") -> Dict[str, str]:
        """
        Summarize the given text
        
        Args:
            text: Input text to summarize
            summary_type: Type of summary (concise, detailed, bullet_points)
        
        Returns:
            Dictionary with summary and metadata
        """
        if self.llm is None:
            raise RuntimeError("LLM not available for summarization")
            
        # Split text into chunks if it's too long
        docs = [Document(page_content=text)]
        
        if len(text) > 4000:
            chunks = self.text_splitter.split_text(text)
            docs = [Document(page_content=chunk) for chunk in chunks]
        
        # Create summarization chain
        if len(docs) > 1:
            chain = load_summarize_chain(self.llm, chain_type="map_reduce")
        else:
            chain = load_summarize_chain(self.llm, chain_type="stuff")
        
        # Generate summary
        summary = chain.run(docs)
        
        # Post-process based on summary type
        if summary_type == "bullet_points":
            summary = self._convert_to_bullets(summary)
        
        return {
            "summary": summary,
            "original_length": len(text),
            "summary_length": len(summary),
            "compression_ratio": round(len(summary) / len(text), 2),
            "summary_type": summary_type
        }
    
    def _convert_to_bullets(self, text: str) -> str:
        """Convert summary to bullet points"""
        if self.llm is None:
            return text  # Return as-is if LLM not available
            
        prompt = f"""Convert the following summary into clear bullet points:

{text}

Bullet points:"""
        
        try:
            chain = llm_service.create_chain(
                prompt_template=prompt,
                input_variables=[]
            )
            return chain.run({})
        except Exception:
            return text  # Fallback if chain creation fails
    
    def summarize_with_focus(self, text: str, focus_area: str) -> Dict[str, str]:
        """
        Summarize text with a specific focus area
        
        Args:
            text: Input text to summarize
            focus_area: Specific aspect to focus on
        
        Returns:
            Dictionary with focused summary
        """
        if self.llm is None:
            raise RuntimeError("LLM not available for summarization")
            
        prompt_template = """Summarize the following text with a focus on {focus_area}:

Text: {text}

Focused Summary:"""
        
        try:
            chain = llm_service.create_chain(
                prompt_template=prompt_template,
                input_variables=["text", "focus_area"]
            )
            
            summary = chain.run({"text": text, "focus_area": focus_area})
            
            return {
                "summary": summary,
                "focus_area": focus_area,
                "original_length": len(text),
                "summary_length": len(summary)
            }
        except Exception as e:
            raise RuntimeError(f"Failed to generate focused summary: {e}")


# Global summarization service instance
summarization_service = SummarizationService()
