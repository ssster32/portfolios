from dataclasses import dataclass


@dataclass(frozen=True)
class AiAssistResult:
    text: str
    feedback: str = ""


def generate_post_text(title, work_type="", description_seed="", target_reader="", tone=""):
    parts = [f"タイトル: {title}"]
    if work_type:
        parts.append(f"作品種別: {work_type}")
    if description_seed:
        parts.append(f"素材: {description_seed}")
    if target_reader:
        parts.append(f"想定読者: {target_reader}")
    if tone:
        parts.append(f"文体: {tone}")
    text = "\n".join(parts)
    return AiAssistResult(text=f"{text}\n\nここにAI生成文を接続します。")


def review_post_text(text, goal=""):
    feedback = goal or "読みやすさ、具体性、作品の魅力が伝わるかを確認します。"
    return AiAssistResult(text=text, feedback=f"ここにAI添削結果を接続します。観点: {feedback}")
