"""Contratos del agente de envíos con MockAPI."""

import datetime as dt

import pytest

from forge_interview.messaging import agent
from forge_interview.messaging.mock_api import MockAPI


@pytest.fixture(autouse=True)
def deterministic_execution(monkeypatch):
    monkeypatch.setattr(agent.time, "sleep", lambda seconds: None)
    monkeypatch.setattr(agent.random, "choice", lambda values: values[0])


def test_sender_cannot_exceed_25_successful_messages():
    number = agent.Numero("+51900000999")
    api = MockAPI()
    contacts = [{"telefono": f"9{index:08d}"} for index in range(26)]
    successful = agent.campana(contacts, [number], "Hola", api)
    assert successful == 25
    assert len(api.log) == 25
    assert number.enviados_hoy == 25


def test_blocked_sender_is_removed_from_rotation():
    blocked = agent.Numero("+51900000001")
    available = agent.Numero("+51900000002")
    api = MockAPI(bloquear=[blocked.telefono])
    result = agent.enviar(blocked, "+51900000003", "Hola", api)
    assert result is False
    assert blocked.bloqueado is True
    assert blocked.enviados_hoy == 0
    assert agent.elegir_numero([blocked, available]) is available


def test_repeated_contact_receives_one_message():
    api = MockAPI()
    contacts = [{"telefono": "900000001"}, {"telefono": "+51 900-000-001"}]
    successful = agent.campana(contacts, [agent.Numero("+51900000999")], "Hola", api)
    assert successful == 1
    assert len(api.log) == 1


def test_campaign_reopens_quota_for_a_sender_exhausted_yesterday():
    sender = agent.Numero("+51900000999")
    sender.ultimo_dia -= dt.timedelta(days=1)
    sender.enviados_hoy = agent.LIMITE_DIARIO
    api = MockAPI()
    contacts = [{"telefono": "900000001"}, {"telefono": "900000002"}]

    assert agent.campana(contacts, [sender], "Hola", api) == 2
    assert sender.ultimo_dia == dt.date.today()
    assert sender.enviados_hoy == 2
    assert len(api.log) == 2


def test_direct_send_respects_daily_quota():
    sender = agent.Numero("+51900000999")
    sender.enviados_hoy = agent.LIMITE_DIARIO
    api = MockAPI()

    assert agent.enviar(sender, "+51900000001", "Hola", api) is False
    assert sender.enviados_hoy == agent.LIMITE_DIARIO
    assert api.log == []


def test_blocked_sender_stays_blocked_after_day_rollover():
    sender = agent.Numero("+51900000999")
    sender.bloqueado = True
    sender.ultimo_dia -= dt.timedelta(days=1)
    api = MockAPI()

    assert agent.elegir_numero([sender]) is None
    assert agent.enviar(sender, "+51900000001", "Hola", api) is False
    assert sender.bloqueado
    assert api.log == []
