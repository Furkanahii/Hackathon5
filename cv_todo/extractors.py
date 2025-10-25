from typing import List, Dict
from .task_schema import Task, TodoPlan

KW = {
    "backend": ["python", "fastapi", "django", "flask", "api"],
    "datasci": ["pandas", "numpy", "sklearn", "regression", "classification"],
    "db": ["sql", "postgres", "mysql", "mongodb", "redis"],
    "ai": ["nlp", "llm", "transformer", "pytorch", "tensorflow"],
}

def _has_any(text: str, words: list[str]) -> bool:
    t = text.lower()
    return any(w in t for w in words)

def rule_based_tasks(cv_text: str) -> List[Task]:
    t: List[Task] = []
    # genel hijyen
    t.append(Task(
        title="CV’yi başlık ve özetle güçlendir",
        description="Özet bölümüne hedef rol + 3 beceri + etki cümlesi ekle",
        category="cv", priority="high", estimate_min=25, due_days=2, evidence="file"
    ))
    t.append(Task(
        title="Projelerde başarı metriği ekle",
        description="Her projeye 1-2 sayısal etki (ör. %X hızlanma, Y kullanıcı)",
        category="cv", priority="high", estimate_min=40, due_days=3, evidence="file"
    ))
    # teknik kapamalar
    if _has_any(cv_text, KW["backend"]) and "test" not in cv_text.lower():
        t.append(Task(
            title="Küçük bir projeye Pytest ekle",
            description="Min. 5 birim testi yaz ve çalıştırma çıktısını ekle",
            category="project", estimate_min=60, due_days=5, evidence="file"
        ))
    if _has_any(cv_text, KW["db"]) and "index" not in cv_text.lower():
        t.append(Task(
            title="SQL performans çalışması yap",
            description="3 sorguyu EXPLAIN et, 1'ini index ile hızlandır",
            category="learning", estimate_min=45, due_days=4, evidence="file"
        ))
    if _has_any(cv_text, KW["ai"]) and "evaluation" not in cv_text.lower():
        t.append(Task(
            title="Model değerlendirme metriği uygula",
            description="Küçük set üzerinde F1/ROUGE hesapla, kısa özet yaz",
            category="learning", estimate_min=50, due_days=6, evidence="summary"
        ))
    if "portfolio" not in cv_text.lower() and "readme" not in cv_text.lower():
        t.append(Task(
            title="Mini portföy/README hazırla",
            description="En iyi 2 projeyi seç, kurulum/çalıştırma ve örnek çıktı ekle",
            category="cv", estimate_min=60, due_days=7, evidence="file"
        ))
    return t

def merge_and_dedup(tasks: List[Task]) -> TodoPlan:
    seen: Dict[str, Task] = {}
    for task in tasks:
        k = task.title.strip().lower()
        if k not in seen:
            seen[k] = task
    return TodoPlan(tasks=list(seen.values()), summary=f"{len(seen)} görev planlandı.")
