"""
AI Documentation & Onboarding - Core modules.
"""
import os
from typing import Dict, Any, List, Optional
from pathlib import Path


class DocGenerator:
    """Generate documentation from code/API definitions."""
    
    def __init__(self, openai_client=None):
        self.ai_client = openai_client
    
    def generate_from_openapi(self, openapi_spec: Dict) -> str:
        """Generate markdown docs from OpenAPI spec."""
        docs = ["# API Documentation\n"]
        
        # Parse info
        info = openapi_spec.get("info", {})
        docs.append(f"## {info.get('title', 'API')}\n")
        docs.append(f"{info.get('description', '')}\n")
        
        # Parse endpoints
        paths = openapi_spec.get("paths", {})
        for path, methods in paths.items():
            for method, details in methods.items():
                docs.append(f"### {method.upper()} {path}\n")
                docs.append(f"**Summary:** {details.get('summary', '')}\n")
                docs.append(f"**Description:** {details.get('description', '')}\n")
                
                # Parameters
                params = details.get("parameters", [])
                if params:
                    docs.append("**Parameters:**\n")
                    docs.append("| Name | In | Type | Required | Description |\n")
                    docs.append("|------|-----|------|----------|-------------|\n")
                    for p in params:
                        required = "Yes" if p.get("required") else "No"
                        docs.append(f"| {p.get('name')} | {p.get('in')} | {p.get('schema', {}).get('type')} | {required} | {p.get('description', '')} |\n")
                
                # Responses
                responses = details.get("responses", {})
                if responses:
                    docs.append("**Responses:**\n")
                    for status, resp in responses.items():
                        docs.append(f"- `{status}`: {resp.get('description', '')}\n")
                
                docs.append("\n")
        
        return "\n".join(docs)
    
    def generate_from_python(self, module_path: Path) -> str:
        """Generate docs from Python source."""
        # Placeholder - would use ast module
        return "# Python Module Documentation\n\nAuto-generated from source."


class QASystem:
    """Interactive Q&A over documentation."""
    
    def __init__(self, openai_client=None):
        self.ai_client = openai_client
        self.docs_context = {}
    
    def add_document(self, doc_id: str, content: str):
        """Add a document to the knowledge base."""
        self.docs_context[doc_id] = content
    
    def answer(self, question: str, doc_ids: List[str]) -> Dict[str, Any]:
        """Answer a question using relevant docs."""
        context_parts = []
        for doc_id in doc_ids:
            if doc_id in self.docs_context:
                context_parts.append(self.docs_context[doc_id])
        
        context = "\n\n".join(context_parts)
        
        # Placeholder for actual AI call
        return {
            "question": question,
            "answer": f"Based on the documentation: [AI-generated answer for: {question}]",
            "sources": doc_ids,
            "confidence": 0.85
        }


class ChangeDetector:
    """Detect changes in code and trigger doc updates."""
    
    def __init__(self, github_client=None):
        self.github = github_client
    
    def check_changes(self, owner: str, repo: str, branch: str = "main") -> List[Dict]:
        """Check for recent changes in repository."""
        # Placeholder - would use GitHub API
        return []
    
    def parse_diff(self, diff: str) -> List[str]:
        """Parse diff to find breaking changes."""
        changes = []
        for line in diff.split("\n"):
            if line.startswith(("+", "-")) and not line.startswith("+++"):
                changes.append(line)
        return changes


# Convenience functions
def create_doc_generator(openai_client=None) -> DocGenerator:
    return DocGenerator(openai_client)

def create_qa_system(openai_client=None) -> QASystem:
    return QASystem(openai_client)

def create_change_detector(github_client=None) -> ChangeDetector:
    return ChangeDetector(github_client)
