import os
from typing import Dict, Any, List

class CitationVerifier:
    """
    Stage 9 Verification Layer:
    Validates that cited file paths exist in the repo snapshot and that
    the specified line ranges exist and contain the code snippet cited.
    """
    def __init__(self, repo_dir: str):
        self.repo_dir = repo_dir

    def verify_citation(self, file_path: str, start_line: int, end_line: int, snippet: str = "") -> Dict[str, Any]:
        target = os.path.join(self.repo_dir, file_path)
        
        # 1. Existence check
        if not os.path.exists(target) or not os.path.isfile(target):
            return {
                "valid": False,
                "reason": f"File '{file_path}' does not exist in repository snapshot.",
                "confidence": "Unverified"
            }
            
        # 2. Line range check
        try:
            with open(target, "r", encoding="utf-8", errors="ignore") as f:
                lines = f.readlines()
                total_lines = len(lines)
                
                if start_line < 1 or end_line > total_lines or start_line > end_line:
                    return {
                        "valid": False,
                        "reason": f"Line range {start_line}-{end_line} is out of bounds (file has {total_lines} lines).",
                        "confidence": "Unverified"
                    }
                    
                actual_content = "".join(lines[start_line - 1 : end_line])
                
                # 3. Snippet match verification (if snippet provided)
                if snippet and snippet.strip() not in actual_content:
                    return {
                        "valid": False,
                        "reason": "Cited code snippet does not match file contents at specified lines.",
                        "confidence": "Low-Confidence"
                    }

                return {
                    "valid": True,
                    "file_path": file_path,
                    "start_line": start_line,
                    "end_line": end_line,
                    "content": actual_content,
                    "confidence": "Extracted"
                }
        except Exception as e:
            return {
                "valid": False,
                "reason": f"Error reading file: {str(e)}",
                "confidence": "Unverified"
            }
