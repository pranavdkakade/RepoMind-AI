import os
import json
from typing import Dict, List, Any

class TechStackProfiler:
    """
    Deterministic Tech Stack Profiler (Stage 1 of GGEV Pipeline).
    Discovers frameworks, languages, databases and tools purely from
    manifest files and config fingerprints—zero LLM guesswork.
    """

    MANIFEST_MAP = {
        "package.json": "Node.js Ecosystem",
        "pyproject.toml": "Python Ecosystem",
        "requirements.txt": "Python Pip",
        "pom.xml": "Java Maven",
        "build.gradle": "Java/Kotlin Gradle",
        "go.mod": "Go Modules",
        "Cargo.toml": "Rust Cargo",
        "Dockerfile": "Docker Container",
        "docker-compose.yml": "Docker Compose Services",
        "schema.prisma": "Prisma ORM"
    }

    def __init__(self, repo_dir: str):
        self.repo_dir = repo_dir

    def profile(self) -> List[Dict[str, Any]]:
        results = []
        for root, _, files in os.walk(self.repo_dir):
            for file in files:
                rel_path = os.path.relpath(os.path.join(root, file), self.repo_dir)
                if file in self.MANIFEST_MAP:
                    detected = self._analyze_manifest(file, os.path.join(root, file), rel_path)
                    results.extend(detected)
        return results

    def _analyze_manifest(self, filename: str, full_path: str, rel_path: str) -> List[Dict[str, Any]]:
        findings = []
        try:
            if filename == "package.json":
                with open(full_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
                    for pkg, evidence_name in [
                        ("react", "React"),
                        ("next", "Next.js"),
                        ("express", "Express.js"),
                        ("vue", "Vue.js"),
                        ("tailwindcss", "Tailwind CSS"),
                        ("@prisma/client", "Prisma ORM")
                    ]:
                        if pkg in deps:
                            findings.append({
                                "name": evidence_name,
                                "category": "Framework/Library",
                                "version": deps.get(pkg),
                                "evidence_file": rel_path,
                                "source_kind": "Extracted"
                            })
            elif filename == "requirements.txt":
                with open(full_path, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip().lower()
                        for lib, evidence_name in [
                            ("fastapi", "FastAPI"),
                            ("django", "Django"),
                            ("flask", "Flask"),
                            ("torch", "PyTorch"),
                            ("tensorflow", "TensorFlow"),
                            ("sqlalchemy", "SQLAlchemy")
                        ]:
                            if line.startswith(lib):
                                findings.append({
                                    "name": evidence_name,
                                    "category": "Framework/Library",
                                    "evidence_file": rel_path,
                                    "source_kind": "Extracted"
                                })
        except Exception:
            pass
        return findings
