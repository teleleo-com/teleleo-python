from __future__ import annotations

import datetime as dt

import pytest

from teleleo._models import parse_datetime
from teleleo.types import (
    Call,
    CallTranscript,
    CallTranscriptStatus,
    DongleListItem,
    DongleOnlineErrorCode,
    DongleWifiClientList,
    Mailing,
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
