from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from tasks.main import create_app


@pytest.fixture
def client() -> Iterator[TestClient]:
    app = create_app()
    # Using `with` ensures FastAPI's startup/shutdown lifespan events actually run
    with TestClient(app) as test_client:
        yield test_client
