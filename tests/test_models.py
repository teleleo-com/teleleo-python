from __future__ import annotations

import datetime as dt
import json

import pytest

from teleleo._models import parse_datetime
from teleleo.types import (
    Call,
    CallFailureReason,
    CallTranscript,
    CallTranscriptStatus,
    Dongle,
    DongleListItem,
    DongleNetworkWebhookEvent,
    DongleOnlineErrorCode,
    DongleOnlineStatus,
    DongleWifiClientList,
    Mailing,
    Pricing,
    Sms,
    SmsStatus,
    SmsType,
)

UTC = dt.timezone.utc


@pytest.mark.parametrize(
    "value, expected",
    [
        ("2026-11-09 12:42:00", dt.datetime(2026, 11, 9, 12, 42, tzinfo=UTC)),
        ("2026-11-09 12:42:00.5", dt.datetime(2026, 11, 9, 12, 42, 0, 500000, tzinfo=UTC)),
        ("2026-11-09 12:42:00.123456", dt.datetime(2026, 11, 9, 12, 42, 0, 123456, tzinfo=UTC)),
        ("2026-11-09T12:42:00Z", dt.datetime(2026, 11, 9, 12, 42, tzinfo=UTC)),
        ("2026-11-09T15:42:00+03:00", dt.datetime(2026, 11, 9, 12, 42, tzinfo=UTC)),
        ("2026-11-09", None),
        ("not a date", None),
        ("2026-13-40 00:00:00", None),
    ],
)
def test_parse_datetime(value: str, expected: object) -> None:
    assert parse_datetime(value) == expected


def test_answer_with_unexpected_values_does_not_raise() -> None:
    sms = Sms.construct_from(
        {
            "sms_id": 10,
            "sms_type_id": 2,
            "sms_status_id": 42,  # a value the library does not know yet
            "sms_source_type_id": None,
            "created_at": "2026-11-09 12:42:00",
            "scheduled_at": "garbage",
            "api_response_data": {"x": 1},  # a field the library does not know
        }
    )
    assert sms.sms_type_id is SmsType.INCOMING
    assert sms.sms_status_id == 42 and not isinstance(sms.sms_status_id, SmsStatus)
    assert sms.sms_source_type_id is None
    assert sms.created_at == dt.datetime(2026, 11, 9, 12, 42, tzinfo=UTC)
    assert sms.scheduled_at == "garbage"
    assert sms.api_response_data == {"x": 1}  # type: ignore[attr-defined]
    assert sms.dongle_id is None  # missing in the answer


def test_nested_models_and_lists() -> None:
    mailing = Mailing.construct_from({"mailing_id": 1, "mailing_history": None, "dongle": {"dongle_id": 3}})
    assert mailing.mailing_history is None
    assert mailing.dongle is not None and mailing.dongle.dongle_id == 3

    sms = Sms.construct_from({"sms_id": 1, "replied_from_sms": {"sms_id": 0, "pdus": [{"pdu": "07"}]}})
    assert isinstance(sms.replied_from_sms, Sms)
    assert sms.replied_from_sms.pdus is not None and sms.replied_from_sms.pdus[0].pdu == "07"


def test_enum_value_null() -> None:
    item = DongleListItem.construct_from({"dongle_id": 1, "dongle_online_error_code_id": None})
    assert item.dongle_online_error_code_id is None
    item = DongleListItem.construct_from({"dongle_id": 1, "dongle_online_error_code_id": 2})
    assert item.dongle_online_error_code_id is DongleOnlineErrorCode.TIMEOUT_ERROR


def test_to_dict_keeps_answer_fields_only() -> None:
    sms = Sms.construct_from({"sms_id": 1, "created_at": "2026-11-09 12:42:00", "extra": True})
    assert sms.to_dict() == {"sms_id": 1, "created_at": "2026-11-09T12:42:00Z", "extra": True}
    assert '"sms_id": 1' in sms.to_json()


def test_call_transcript() -> None:
    call = Call.construct_from(
        {"call_id": 1234, "transcript": {"call_transcript_id": 7, "call_transcript_status_id": 2}}
    )
    assert call.transcript is not None
    assert call.transcript.call_transcript_status_id is CallTranscriptStatus.READY
    assert Call.construct_from({"call_id": 1235}).transcript is None  # the key is absent for a call without one

    transcript = CallTranscript.construct_from(
        {
            "call_transcript_id": 7,
            "call_id": 1234,
            "call_transcript_status_id": 2,
            "language": "english",
            "segments": [{"side": "peer", "start_ms": 1520, "end_ms": 4310, "text": "Hello"}],
            "created_at": "2026-11-20 10:15:30",
            "finished_at": "2026-11-20 10:17:02",
        }
    )
    assert transcript.call_transcript_status_id is CallTranscriptStatus.READY
    assert transcript.segments[0].side == "peer" and transcript.segments[0].text == "Hello"
    assert transcript.finished_at == dt.datetime(2026, 11, 20, 10, 17, 2, tzinfo=UTC)


def test_dongle_wifi_clients() -> None:
    answer = DongleWifiClientList.construct_from(
        {
            "clients": [{"mac": "a4:5e:60:c2:11:07", "ip": None, "hostname": "Pixel-7", "connected_time": 754}],
            "count": 1,
            "updated_at": "2026-11-09 12:00:00",
        }
    )
    assert answer.count == 1 and answer.clients[0].hostname == "Pixel-7" and answer.clients[0].ip is None
    assert answer.updated_at == dt.datetime(2026, 11, 9, 12, tzinfo=UTC)


def test_lifetime_modem_and_settings() -> None:
    item = DongleListItem.construct_from(
        {
            "dongle_id": 1,
            "is_trial": False,
            "is_tariff_package_active": True,
            "is_lifetime": True,
            "tariff_package_end": None,
            "trial_end": None,
            "dongle_setting": {
                "is_offline_notification_enabled": True,
                "is_wifi_isolation_enabled": True,
                "is_usb_gateway_enabled": False,
            },
        }
    )
    assert item.is_lifetime is True and item.tariff_package_end is None
    assert item.dongle_setting is not None
    assert item.dongle_setting.is_wifi_isolation_enabled is True
    assert item.dongle_setting.is_usb_gateway_enabled is False

    dongle = Dongle.construct_from(
        {
            "dongle_id": 1,
            "is_lifetime": False,
            "dongle_setting": {"is_usb_gateway_enabled": True},
            "public_vpn_server": {"type": "IKEv2", "address": "gw.teleleo.com", "remote_id": "gw.teleleo.com"},
        }
    )
    assert dongle.is_lifetime is False
    assert dongle.dongle_setting is not None and dongle.dongle_setting.is_usb_gateway_enabled is True
    assert dongle.dongle_setting.is_wifi_isolation_enabled is None  # absent in the answer
    assert dongle.public_vpn_server is not None and dongle.public_vpn_server.address == "gw.teleleo.com"


def test_pricing() -> None:
    pricing = Pricing.construct_from(
        {
            "subscriptions": [
                {
                    "id": "yearly",
                    "name": "Annuel",
                    "period_type": "year",
                    "period": 1,
                    "prices": {"GBP": "100.00", "EUR": "120.00"},
                }
            ],
            "products": [
                {
                    "id": "teleleo-modem",
                    "name": "Modem Teleleo",
                    "prices": {"EUR": "42.00", "USD": "45.00"},
                    "trial": {"period_type": "day", "period": 30},
                    "prepaid": None,
                    "url": "https://teleleo.com/products/teleleo-modem",
                    "is_available": True,
                }
            ],
            "features": [],
        }
    )
    yearly, modem = pricing.subscriptions[0], pricing.products[0]
    assert yearly.id == "yearly" and yearly.prices.GBP == "100.00" and yearly.prices.EUR == "120.00"
    assert modem.prices.GBP is None and modem.prices.EUR == "42.00"
    assert modem.prices.USD == "45.00"  # type: ignore[attr-defined]  # a currency the library does not know yet
    assert modem.prices.to_dict() == {"EUR": "42.00", "USD": "45.00"}
    assert modem.prepaid is None and modem.trial is not None and modem.trial.period == 30
    assert pricing.features == []


def test_call_of_a_call_mailing_that_was_not_received() -> None:
    call = Call.construct_from(
        {"call_id": 7, "call_status_id": 5, "call_failure_reason_id": 2, "dongle_error_code": 3003}
    )
    assert call.call_failure_reason_id is CallFailureReason.MODEM_ERROR and call.dongle_error_code == 3003
    other = Call.construct_from({"call_id": 8, "call_failure_reason_id": None, "dongle_error_code": None})
    assert other.call_failure_reason_id is None and other.dongle_error_code is None
    unknown = Call.construct_from({"call_id": 9, "call_failure_reason_id": 99})
    assert unknown.call_failure_reason_id == 99  # a reason the library does not know yet is kept


def test_call_mailing_counts_and_modem_without_sim() -> None:
    mailing = Mailing.construct_from(
        {
            "mailing_id": 1,
            "count_successful_calls": 9,
            "count_unsuccessful_calls": 2,
            "count_pending_calls": 1,
            "dongle": {"dongle_id": 3, "is_sim_inserted": False, "sim_state_id": 3},
        }
    )
    assert (mailing.count_successful_calls, mailing.count_unsuccessful_calls, mailing.count_pending_calls) == (9, 2, 1)
    assert mailing.dongle is not None and mailing.dongle.is_sim_inserted is False
    assert mailing.dongle.sim_state_id == 3
    sms_mailing = Mailing.construct_from({"mailing_id": 2, "count_successful_calls": None})
    assert sms_mailing.count_successful_calls is None and sms_mailing.count_pending_calls is None
    assert DongleListItem.construct_from({"dongle_id": 3, "is_sim_inserted": None}).is_sim_inserted is None
    assert Dongle.construct_from({"dongle_id": 3, "is_sim_inserted": True}).is_sim_inserted is True
    assert DongleListItem.construct_from({"dongle_id": 3, "sim_state_id": 1}).sim_state_id == 1
    assert DongleListItem.construct_from({"dongle_id": 3}).sim_state_id is None
    assert Dongle.construct_from({"dongle_id": 3, "sim_state_id": None}).sim_state_id is None
    assert Dongle.construct_from({"dongle_id": 3, "sim_state_id": 42}).sim_state_id == 42


def test_dongle_network_webhook_event() -> None:
    body = (
        '{"event_id": "0b6c8a3e-7d1f-4c2a-9e55-2f0d7c1b9a10", "event": "dongle.offline", '
        '"occurred_at": "2026-12-02 10:00:00", "dongle": {"dongle_id": 1, "name": "Office", "number": null}, '
        '"dongle_online_status": 1, "offline_since": "2026-12-02 09:58:00"}'
    )
    event = DongleNetworkWebhookEvent.construct_from(json.loads(body))
    assert event.event_id == "0b6c8a3e-7d1f-4c2a-9e55-2f0d7c1b9a10" and event.event == "dongle.offline"
    assert event.occurred_at == dt.datetime(2026, 12, 2, 10, 0, tzinfo=UTC)
    assert event.dongle.dongle_id == 1 and event.dongle.name == "Office" and event.dongle.number is None
    assert event.dongle_online_status is DongleOnlineStatus.OFFLINE
    assert event.offline_since == "2026-12-02 09:58:00"
