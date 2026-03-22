import copy
import pytest

from src import app as app_module


@pytest.fixture(autouse=True)
def reset_activities():
    """Reset the in-memory activities store to the initial state for each test."""
    initial = copy.deepcopy(app_module.activities)
    app_module.activities.clear()
    app_module.activities.update(initial)
    yield
    app_module.activities.clear()
    app_module.activities.update(initial)
