"""
Test Suite — CI/CD Pipeline Demo
CodTech IT Solutions DevOps Internship

Covers:
  - Unit tests  : individual endpoint responses
  - Integration : multi-step API flows
  - Edge cases  : error handling
"""
import sys
import os
import json
import pytest

# Make sure the app module is importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from app import app as flask_app  # noqa: E402


# ── Fixtures ──────────────────────────────────────────────────────────────────

@pytest.fixture
def client():
    """Flask test client with testing mode enabled."""
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as c:
        yield c


# ── Health check ──────────────────────────────────────────────────────────────

class TestHealthEndpoint:

    def test_health_returns_200(self, client):
        r = client.get("/health")
        assert r.status_code == 200

    def test_health_content_type_is_json(self, client):
        r = client.get("/health")
        assert r.content_type == "application/json"

    def test_health_status_is_healthy(self, client):
        data = json.loads(client.get("/health").data)
        assert data["status"] == "healthy"

    def test_health_has_version(self, client):
        data = json.loads(client.get("/health").data)
        assert "version" in data

    def test_health_has_timestamp(self, client):
        data = json.loads(client.get("/health").data)
        assert "timestamp" in data

    def test_health_has_hostname(self, client):
        data = json.loads(client.get("/health").data)
        assert "hostname" in data


# ── Home page ─────────────────────────────────────────────────────────────────

class TestHomeEndpoint:

    def test_home_returns_200(self, client):
        r = client.get("/")
        assert r.status_code == 200

    def test_home_returns_html(self, client):
        r = client.get("/")
        assert b"CI/CD" in r.data

    def test_home_contains_pipeline_text(self, client):
        r = client.get("/")
        assert b"Pipeline" in r.data


# ── Info endpoint ─────────────────────────────────────────────────────────────

class TestInfoEndpoint:

    def test_info_returns_200(self, client):
        r = client.get("/api/info")
        assert r.status_code == 200

    def test_info_has_tech_stack(self, client):
        data = json.loads(client.get("/api/info").data)
        assert "tech_stack" in data
        assert isinstance(data["tech_stack"], list)
        assert len(data["tech_stack"]) > 0

    def test_info_has_pipeline_stages(self, client):
        data = json.loads(client.get("/api/info").data)
        assert "pipeline_stages" in data
        assert "lint" in data["pipeline_stages"]
        assert "test" in data["pipeline_stages"]

    def test_info_has_author(self, client):
        data = json.loads(client.get("/api/info").data)
        assert "author" in data

    def test_info_flask_in_stack(self, client):
        data = json.loads(client.get("/api/info").data)
        assert "Flask" in data["tech_stack"]


# ── Calculator endpoint ───────────────────────────────────────────────────────

class TestCalculatorEndpoint:

    def test_add(self, client):
        data = json.loads(client.get("/api/calculator/add/10/5").data)
        assert data["result"] == 15.0

    def test_subtract(self, client):
        data = json.loads(client.get("/api/calculator/subtract/10/5").data)
        assert data["result"] == 5.0

    def test_multiply(self, client):
        data = json.loads(client.get("/api/calculator/multiply/4/5").data)
        assert data["result"] == 20.0

    def test_divide(self, client):
        data = json.loads(client.get("/api/calculator/divide/10/2").data)
        assert data["result"] == 5.0

    def test_divide_by_zero_returns_400(self, client):
        r = client.get("/api/calculator/divide/10/0")
        assert r.status_code == 400

    def test_divide_by_zero_has_error_message(self, client):
        data = json.loads(client.get("/api/calculator/divide/10/0").data)
        assert "error" in data

    def test_unknown_operation_returns_400(self, client):
        r = client.get("/api/calculator/modulo/10/3")
        assert r.status_code == 400

    def test_add_negative_numbers(self, client):
        data = json.loads(client.get("/api/calculator/add/-5/3").data)
        assert data["result"] == -2.0

    def test_multiply_by_zero(self, client):
        data = json.loads(client.get("/api/calculator/multiply/100/0").data)
        assert data["result"] == 0.0

    def test_response_includes_operands(self, client):
        data = json.loads(client.get("/api/calculator/add/7/3").data)
        assert data["a"] == 7.0
        assert data["b"] == 3.0


# ── Stats endpoint ────────────────────────────────────────────────────────────

class TestStatsEndpoint:

    def test_stats_returns_200(self, client):
        r = client.get("/api/stats")
        assert r.status_code == 200

    def test_stats_has_mean(self, client):
        data = json.loads(client.get("/api/stats").data)
        assert "mean" in data
        assert data["mean"] == 30.0

    def test_stats_has_count(self, client):
        data = json.loads(client.get("/api/stats").data)
        assert data["count"] == 5

    def test_stats_has_sum(self, client):
        data = json.loads(client.get("/api/stats").data)
        assert data["sum"] == 150

    def test_stats_has_std_dev(self, client):
        data = json.loads(client.get("/api/stats").data)
        assert "std_dev" in data
        assert data["std_dev"] > 0


# ── Integration tests ─────────────────────────────────────────────────────────

class TestIntegration:

    def test_health_then_info(self, client):
        """Simulate a monitoring agent checking health, then reading app info."""
        h = json.loads(client.get("/health").data)
        assert h["status"] == "healthy"

        i = json.loads(client.get("/api/info").data)
        assert i["version"] == h["version"]   # versions must match

    def test_calculator_chain(self, client):
        """Add two numbers, then multiply the result."""
        add_result  = json.loads(client.get("/api/calculator/add/6/4").data)["result"]
        mult_result = json.loads(
            client.get(f"/api/calculator/multiply/{add_result}/3").data
        )["result"]
        assert mult_result == 30.0

    def test_all_endpoints_reachable(self, client):
        """Smoke test — all endpoints must return non-500."""
        endpoints = ["/", "/health", "/api/info", "/api/stats",
                     "/api/calculator/add/1/1"]
        for ep in endpoints:
            r = client.get(ep)
            assert r.status_code < 500, f"{ep} returned {r.status_code}"
