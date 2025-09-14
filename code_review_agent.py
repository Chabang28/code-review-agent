from typing import List
import datetime

# --- Core Code Review Agent ---
class CodeReviewAgent:
    def __init__(self):
        self.review_comments = []

    def review_code(self, code: str) -> List[str]:
        comments = []
        if len(code) > 200:
            comments.append("Code is too long; consider breaking it into smaller functions.")
        if "print(" in code:
            comments.append("Avoid using print statements in production code; use logging instead.")
        if "TODO" in code:
            comments.append("There are unfinished tasks (TODOs) in the code.")
        if "== True" in code or "== False" in code:
            comments.append("Avoid comparing directly to True/False; use the boolean expression itself.")

        if not comments:
            comments.append("No major issues found. Good job!")

        self.review_comments = comments
        return comments

    # --- Commit Message Generator ---
    def generate_commit_message(self, changes_summary: str) -> str:
        commit_message = f"feat: {changes_summary.strip().capitalize()}"
        return commit_message

    # --- Markdown Review Writer ---
    def write_review_to_markdown(self, filename: str = "code_review.md") -> str:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"# Code Review Report\n")
            f.write(f"_Generated on {timestamp}_\n\n")
            for idx, comment in enumerate(self.review_comments, start=1):
                f.write(f"{idx}. {comment}\n")
        return f"Review written to {filename}"
