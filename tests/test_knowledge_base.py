"""Field-pack knowledge base: retrieval per field, endpoint auth, chat use."""
import os

os.environ["MASTER_CREOX_ADMIN_KEY"] = "test-admin"
os.environ["DATABASE_PATH"] = ":memory:"

from fastapi.testclient import TestClient  # noqa: E402

from app.main import create_app  # noqa: E402
from app.services.creox_engine import CreoXEngine  # noqa: E402
from app.services.knowledge_base import (  # noqa: E402
    knowledge_categories,
    search_knowledge,
    total_entries,
)

client = TestClient(create_app())
ADMIN = {"X-Admin-Key": "test-admin"}


def _ask(q):
    return CreoXEngine().complete([{"role": "user", "content": q}], "creox").reply


def _top_field(query):
    results = search_knowledge(query, limit=1)
    assert results, query
    return results[0]["field"]


# --- one query per field pack ---
def test_field_cyber_security():
    assert _top_field("fake hotel booking scam se kaise bache") == "cyber-security"


def test_field_indian_laws():
    r = search_knowledge("BNS 318 cheating ki saza kya hai", limit=1)
    assert r[0]["field"] == "indian-laws"
    assert "7 years" in r[0]["content"]


def test_field_programming_python_java_js():
    assert _top_field("python list append kaise kare") == "programming"
    assert _top_field("java oop encapsulation") == "programming"
    assert _top_field("javascript async await promise") == "programming"


def test_field_ai_ml():
    assert _top_field("machine learning kya hai") == "ai-ml"


def test_field_study():
    assert _top_field("padhai kaise kare exam preparation") == "study"


def test_field_video_creation():
    assert _top_field("animated video kaise banaye") == "video-creation"


def test_field_motivation():
    r = search_knowledge("subah jaldi uthna hai", limit=1)
    assert r[0]["field"] == "motivation"


def test_field_science():
    assert _top_field("aasmaan neela kyun hai") == "science"


def test_field_history():
    assert _top_field("vijay diwas 16 december 1971") == "history"


def test_field_festival():
    assert _top_field("diwali kyun manate hain") == "festival-culture"


def test_field_project_registry():
    r = search_knowledge("SentinelAI kya karta hai", limit=1)
    assert r[0]["field"] == "project-registry"
    assert "simulated traffic" in r[0]["content"]


def test_categories_cover_all_packs():
    cats = knowledge_categories()
    assert len(cats) == 11
    assert all(c["entries"] > 0 for c in cats)
    assert sum(c["entries"] for c in cats) == total_entries()


def test_field_filter():
    results = search_knowledge("cheating law saza", field="indian-laws", limit=5)
    assert results
    assert all(r["field"] == "indian-laws" for r in results)


# --- chat engine uses the knowledge base, old behaviour preserved ---
def test_chat_answers_law_question():
    assert "7 years" in _ask("BNS 318 me kitni saza hai?")


def test_chat_answers_motivation_question():
    assert "jaldi" in _ask("subah jaldi uthna hai, kaise karu?").lower()


def test_chat_old_cyber_and_ccpp_still_work():
    assert "Phishing" in _ask("what is phishing?")
    assert "dereference" in _ask("what is a pointer in C?").lower()


def test_chat_outside_still_honest_fallback():
    assert "don't have a reliable answer" in _ask("what is quantum entanglement?")


# --- endpoint: any valid key, no key rejected ---
def test_knowledge_endpoint_requires_key():
    assert client.get("/api/v1/knowledge/search", params={"q": "bns 318"}).status_code == 401


def test_knowledge_endpoint_search_and_categories():
    key = client.post("/api/v1/keys", json={"name": "kb", "scopes": ["chat"]},
                      headers=ADMIN).json()["key"]
    h = {"X-API-Key": key}
    r = client.get("/api/v1/knowledge/search",
                   params={"q": "fake hotel booking scam"}, headers=h)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["results"][0]["field"] == "cyber-security"
    assert body["total_entries"] == total_entries()
    c = client.get("/api/v1/knowledge/categories", headers=h)
    assert c.status_code == 200
    assert len(c.json()["categories"]) == 11
