from pathlib import Path
import re


KNOWLEDGE_BASE = Path(__file__).resolve().parent.parent / "knowledge_base"


STOP_WORDS = {
    "the", "is", "what", "how", "why", "when", "where",
    "a", "an", "and", "or", "to", "of", "in", "on",
    "في", "من", "إلى", "على", "ما", "ماذا", "كيف",
}


def tokenize(text):
    words = set(re.findall(r"[a-zA-Z\u0600-\u06FF]+", text.lower()))
    return words - STOP_WORDS

def load_articles():
    articles = []
    for path in sorted(KNOWLEDGE_BASE.glob("*.md")):
        articles.append({
            "source": path.name,
            "text": path.read_text(encoding="utf-8"),
        })
    return articles


def answer_question(question):
    question_words = tokenize(question)
    best_article = None
    best_score = 0

    for article in load_articles():
        article_words = tokenize(article["text"])
        score = len(question_words & article_words)
        if score > best_score:
            best_score = score
            best_article = article

    if best_article is None or best_score == 0:
        return {
            "answer": "I could not find a reliable answer. Please escalate this issue to a support engineer.",
            "source": None,
            "confidence": 0,
        }

    return {
        "answer": best_article["text"],
        "source": best_article["source"],
        "confidence": best_score,
    }


if __name__ == "__main__":
    question = input("Ask your IT support question: ")
    result = answer_question(question)
    print("\nSource:", result["source"])
    print("Confidence:", result["confidence"])
    print("\n", result["answer"])
