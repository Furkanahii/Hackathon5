import asyncio, json, sys
from pathlib import Path
from .todo_agent import TodoAgent

async def main(cv_pdf: str):
    agent = TodoAgent()
    out = await agent.run([{"cv_path": cv_pdf, "max_tasks": 8}])
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanım: python -m cv_todo.run_todo <cv.pdf>")
        raise SystemExit(1)
    p = Path(sys.argv[1])
    if not p.exists():
        print(f"Dosya yok: {p}")
        raise SystemExit(2)
    asyncio.run(main(str(p)))
