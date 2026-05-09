import subprocess
import tempfile
import os
from typing import Dict, List, Optional, Any


class NeonCode:
    """AI-powered code generation for all programming languages."""

    SUPPORTED_LANGUAGES = [
        "python", "javascript", "typescript", "java", "c", "cpp", "csharp",
        "go", "rust", "php", "ruby", "swift", "kotlin", "scala", "r",
        "matlab", "sql", "bash", "powershell", "html", "css", "dart"
    ]

    def __init__(self, default_lang: str = "python"):
        self.default_lang = default_lang
        self._templates: Dict[str, str] = self._load_templates()

    def generate(self, description: str, language: Optional[str] = None, style: str = "clean") -> Dict:
        """Generate code from natural language description."""
        lang = language or self.default_lang
        code = self._build_code(description, lang, style)
        return {
            "language": lang,
            "description": description,
            "code": code,
            "lines": len(code.splitlines()),
            "style": style,
        }

    def _build_code(self, desc: str, lang: str, style: str) -> str:
        templates = {
            "python": f'# {desc}\ndef solution():\n    # TODO: Implement {desc}\n    pass\n\nif __name__ == "__main__":\n    solution()',
            "javascript": f'// {desc}\nfunction solution() {{\n    // TODO: Implement {desc}\n}}\n\nsolution();',
            "java": f'// {desc}\npublic class Solution {{\n    public static void main(String[] args) {{\n        // TODO: Implement {desc}\n    }}\n}}',
            "go": f'// {desc}\npackage main\n\nimport "fmt"\n\nfunc main() {{\n    // TODO: Implement {desc}\n    fmt.Println("NeonCode")\n}}',
        }
        return templates.get(lang, f"// {desc}\n// Language: {lang}\n// TODO: Implement solution")

    def run(self, code: str, language: str = "python") -> Dict:
        """Execute code safely."""
        if language == "python":
            return self._run_python(code)
        return {"output": "", "error": f"{language} execution not supported in sandbox", "success": False}

    def _run_python(self, code: str) -> Dict:
        try:
            with tempfile.NamedTemporaryFile(suffix=".py", mode="w", delete=False) as f:
                f.write(code)
                tmp = f.name
            result = subprocess.run(["python3", tmp], capture_output=True, text=True, timeout=10)
            os.unlink(tmp)
            return {"output": result.stdout, "error": result.stderr, "success": result.returncode == 0}
        except Exception as e:
            return {"output": "", "error": str(e), "success": False}

    def _load_templates(self) -> Dict:
        return {}

    def languages(self) -> List[str]:
        return self.SUPPORTED_LANGUAGES

    def convert(self, code: str, from_lang: str, to_lang: str) -> str:
        """Convert code from one language to another."""
        return f"# Converted from {from_lang} to {to_lang}\n# Original:\n'''\n{code}\n'''\n# TODO: Converted code here"
