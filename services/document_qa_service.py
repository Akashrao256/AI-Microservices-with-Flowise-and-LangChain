from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import DocArrayInMemorySearch
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain.docstore.document import Document
from services.llm_service import llm_service
from config import settings
import os
from typing import Dict, List, Optional


class DocumentQAService:
    """Service for Q&A over documents"""
    
    def __init__(self):
        self.llm = llm_service.get_llm()
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap
        )
        self.vector_stores: Dict[str, DocArrayInMemorySearch] = {}
            
        
    def add_document(self, text: str, collection_name: str = "default", 
                    metadata: Optional[Dict] = None) -> Dict[str, str]:
        """
        Add a document to the vector store
        
        Args:
            text: Document text
            collection_name: Name of the collection
            metadata: Optional metadata for the document
        
        Returns:
            Status dictionary
        """
        # Split text into chunks
        chunks = self.text_splitter.split_text(text)
        
        # Create documents with metadata
        documents = [
            Document(page_content=chunk, metadata=metadata or {})
            for chunk in chunks
        ]
        
        # Create or update vector store
        if collection_name in self.vector_stores:
            # Add documents to existing store
            self.vector_stores[collection_name].add_documents(documents)
        else:
            self.vector_stores[collection_name] = DocArrayInMemorySearch.from_documents(
                documents, self.embeddings
            )
        
        return {
            "status": "success",
            "collection": collection_name,
            "chunks_added": len(chunks),
            "message": f"Document added to collection '{collection_name}'"
        }
    
    def query_documents(self, question: str, collection_name: str = "default",
                       k: int = 3) -> Dict:
        """
        Query documents with a question
        
        Args:
            question: Question to ask
            collection_name: Name of the collection to query
            k: Number of relevant documents to retrieve
        
        Returns:
            Answer dictionary with sources
        """
        if collection_name not in self.vector_stores:
            return {
                "error": f"Collection '{collection_name}' not found. Please add documents first.",
                "available_collections": self.list_collections()
            }
        
        # Create retrieval QA chain
        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vector_stores[collection_name].as_retriever(
                search_kwargs={"k": k}
            ),
            return_source_documents=True
        )
        
        # Get answer
        result = qa_chain({"query": question})
        
        # Format response
        sources = [
            {
                "content": doc.page_content[:200] + "...",
                "metadata": doc.metadata
            }
            for doc in result.get("source_documents", [])
        ]
        
        return {
            "question": question,
            "answer": result["result"],
            "sources": sources,
            "collection": collection_name
        }
    
    def list_collections(self) -> List[str]:
        """List all available collections"""
        return list(self.vector_stores.keys())
    
    def delete_collection(self, collection_name: str) -> Dict[str, str]:
        """Delete a collection"""
        if collection_name in self.vector_stores:
            del self.vector_stores[collection_name]
            return {
                "status": "success",
                "message": f"Collection '{collection_name}' deleted"
            }
        
        return {
            "status": "error",
            "message": f"Collection '{collection_name}' not found"
        }


# Global document QA service instance
document_qa_service = DocumentQAService()
