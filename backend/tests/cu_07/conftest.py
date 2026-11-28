import pytest
from schemas.student import AssistantRequest, ChatMessage
from services.assistant_service import AssistantService


@pytest.fixture
def service():
    return AssistantService()


@pytest.fixture
def solicitud():
    return AssistantRequest(
        messages=[ChatMessage(role="user", text="¿Por qué me da error?")],
        code='printsdsdsd("Hola Mundo")',
        language="python",
        terminal_output="NameError: name 'printsdsdsd' is not defined",
    )
