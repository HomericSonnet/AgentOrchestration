from src.sdk.client import OrchestratorClient


class TestOrchestratorClient:
    def test_build_url_strips_trailing_base_slash(self):
        client = OrchestratorClient(base_url="https://example.com/", api_key="test-key")

        assert client._build_url("/agents") == "https://example.com/api/v2/agents"

    def test_build_url_accepts_path_without_leading_slash(self):
        client = OrchestratorClient(base_url="https://example.com/api-root/", api_key="test-key")

        assert client._build_url("agents") == "https://example.com/api-root/api/v2/agents"
