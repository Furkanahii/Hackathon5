from typing import Dict, Any, List
from .base_agent import BaseAgent
from .pdf_converter import convert_pdf_to_text
from .extractors import rule_based_tasks, merge_and_dedup
from .task_schema import Task

SYSTEM = (
    "CV metninden yapılacak görev listesi üret. "
    "Türkçe, kısa başlıklar ve net açıklamalar kullan. "
    "JSON dışında metin yazma. Anahtar: tasks[], summary."
)

class TodoAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="TodoAgent", instructions=SYSTEM)

    async def run(self, messages: list) -> Dict[str, Any]:
        """
        messages[0] = {"cv_path": "...", "max_tasks": 7}
        """
        args = messages[0]
        cv_path = args["cv_path"]
        max_tasks = int(args.get("max_tasks", 7))

        text, method = convert_pdf_to_text(cv_path)
        if not text.strip():
            return {"tasks": [], "summary": "CV metni okunamadı."}

        # 1) Kural tabanlı görevler
        rb = rule_based_tasks(text)

        # 2) LLM varsa zenginleştir (yoksa boş döner, sorun değil)
        prompt = (
            "Aşağıdaki CV metnine göre 3-5 görev öner. "
            "Kısa başlık, açıklama, kategori, öncelik, süre(dk), due_days ve evidence alanları olsun. "
            "JSON dışı yazma.\n\n"
            f"CV_TEXT (method={method}):\n{text[:6000]}"
        )
        llm_out = self._parse_json_safely(self._query_ollama(prompt))

        llm_tasks: List[Task] = []
        if isinstance(llm_out, dict) and isinstance(llm_out.get("tasks"), list):
            for it in llm_out["tasks"]:
                try:
                    llm_tasks.append(Task(**it))
                except Exception:
                    continue

        plan = merge_and_dedup(rb + llm_tasks)
        plan.tasks = plan.tasks[:max_tasks]
        return plan.model_dump()
