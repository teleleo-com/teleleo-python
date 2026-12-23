# File generated from spec/openapi.yaml by scripts/generate.py. Do not edit by hand.
"""One request per operation of the spec: method, path, auth header, required body fields and the result type.

Without an API key the operations that need one raise before anything is sent; the public ones still work.
A deprecated operation emits DeprecationWarning on every call.
"""

from __future__ import annotations

import contextlib
import json
from typing import Any, ContextManager, Dict, List, Optional

import httpx
import pytest
import respx

import teleleo.types as types
from teleleo import AsyncPage, AsyncTeleleo, SyncPage, Teleleo, TeleleoError

BASE_URL = "https://api.example.test/react_api"

CASES: List[Any] = [
    ("calls", "list", [], {}, "GET", "/call", {"data": {"calls": [{}], "total_count": 1}}, "page", "Call", []),
    (
        "calls",
        "get_transcript",
        [1001],
        {},
        "GET",
        "/call/1001/transcript",
        {"data": {}},
        "model",
        "CallTranscript",
        [],
    ),
    (
        "contacts",
        "list",
        [],
        {},
        "GET",
        "/contact",
        {"data": {"contacts": [{}], "total_count": 1}},
        "page",
        "Contact",
        [],
    ),
    (
        "contacts",
        "create",
        [],
        {"phone": "x", "name": "x", "contact_group_ids": [1]},
        "POST",
        "/contact",
        {"data": {}},
        "model",
        "Contact",
        ["phone", "name", "contact_group_ids"],
    ),
    ("contacts", "get", [1004], {}, "GET", "/contact/1004", {"data": {}}, "model", "Contact", []),
    (
        "contacts",
        "update",
        [1005],
        {"phone": "x", "name": "x", "contact_group_ids": [1]},
        "PUT",
        "/contact/1005",
        {"data": {}},
        "model",
        "Contact",
        ["phone", "name", "contact_group_ids"],
    ),
    ("contacts", "delete", [1006], {}, "DELETE", "/contact/1006", {"data": {"status": True}}, "status", "bool", []),
    (
        "contact_groups",
        "list",
        [],
        {},
        "GET",
        "/contact-group",
        {"data": {"contact_groups": [{}], "total_count": 1}},
        "page",
        "ContactGroup",
        [],
    ),
    (
        "contact_groups",
        "create",
        [],
        {"name": "x", "contact_ids": [1]},
        "POST",
        "/contact-group",
        {"data": {}},
        "model",
        "ContactGroup",
        ["name", "contact_ids"],
    ),
    ("contact_groups", "get", [1009], {}, "GET", "/contact-group/1009", {"data": {}}, "model", "ContactGroup", []),
    (
        "contact_groups",
        "update",
        [1010],
        {"name": "x", "contact_ids": [1]},
        "PUT",
        "/contact-group/1010",
        {"data": {}},
        "model",
        "ContactGroup",
        ["name", "contact_ids"],
    ),
    (
        "contact_groups",
        "delete",
        [1011],
        {},
        "DELETE",
        "/contact-group/1011",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "dongles",
        "list",
        [],
        {},
        "GET",
        "/dongle",
        {"data": {"dongles": [{}], "total_count": 1}},
        "page",
        "DongleListItem",
        [],
    ),
    ("dongles", "reboot", [1013], {}, "POST", "/dongle/1013/reboot", {"data": {"status": True}}, "status", "bool", []),
    (
        "mailings",
        "list",
        [],
        {},
        "GET",
        "/mailing",
        {"data": {"mailings": [{}], "total_count": 1}},
        "page",
        "Mailing",
        [],
    ),
    (
        "mailings",
        "create",
        [],
        {"name": "x", "mailing_type_id": 1, "mailing_entity_type_id": 1, "dongle_id": 1},
        "POST",
        "/mailing",
        {"data": {}},
        "model",
        "Mailing",
        ["name", "mailing_type_id", "mailing_entity_type_id", "dongle_id"],
    ),
    (
        "mailings",
        "create_sms",
        [],
        {"name": "x", "text": "x", "mailing_type_id": 1, "dongle_id": 1},
        "POST",
        "/mailing/sms",
        {"data": {}},
        "model",
        "Mailing",
        ["name", "text", "mailing_type_id", "dongle_id"],
    ),
    (
        "mailings",
        "create_call",
        [],
        {"name": "x", "mailing_type_id": 1, "dongle_id": 1},
        "POST",
        "/mailing/call",
        {"data": {}},
        "model",
        "Mailing",
        ["name", "mailing_type_id", "dongle_id"],
    ),
    ("mailings", "get", [1018], {}, "GET", "/mailing/1018", {"data": {}}, "model", "Mailing", []),
    ("mailings", "update", [1019], {}, "PUT", "/mailing/1019", {"data": {}}, "model", "Mailing", []),
    ("mailings", "delete", [1020], {}, "DELETE", "/mailing/1020", {"data": {"status": True}}, "status", "bool", []),
    (
        "redirections",
        "list",
        [],
        {},
        "GET",
        "/redirection",
        {"data": {"redirections": [{}], "total_count": 1}},
        "page",
        "Redirection",
        [],
    ),
    (
        "redirections",
        "create",
        [],
        {"condition": {}, "name": "x", "params": {}, "redirection_type_id": 1},
        "POST",
        "/redirection",
        {"data": {}},
        "model",
        "Redirection",
        ["condition", "name", "params", "redirection_type_id"],
    ),
    ("redirections", "get", [1023], {}, "GET", "/redirection/1023", {"data": {}}, "model", "Redirection", []),
    (
        "redirections",
        "update",
        [1024],
        {"condition": {}, "name": "x", "params": {}, "redirection_type_id": 1},
        "PUT",
        "/redirection/1024",
        {"data": {}},
        "model",
        "Redirection",
        ["condition", "name", "params", "redirection_type_id"],
    ),
    (
        "redirections",
        "delete",
        [1025],
        {},
        "DELETE",
        "/redirection/1025",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "ussd",
        "list",
        [1026],
        {},
        "GET",
        "/dongle/1026/ussd",
        {"data": {"ussds": [{}], "total_count": 1}},
        "page",
        "Ussd",
        [],
    ),
    ("ussd", "send", [1027], {"command": "x"}, "POST", "/dongle/1027/ussd", {"data": {}}, "model", "Ussd", ["command"]),
    ("ussd", "get", [1028, 1028], {}, "GET", "/dongle/1028/ussd/1028", {"data": {}}, "model", "Ussd", []),
    (
        "ussd",
        "delete",
        [1029, 1029],
        {},
        "DELETE",
        "/dongle/1029/ussd/1029",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "sms",
        "send",
        [1030],
        {"number": "x", "message": "x"},
        "POST",
        "/dongle/1030/outgoing-sms",
        {"data": {}},
        "model",
        "Sms",
        ["number", "message"],
    ),
    (
        "sms",
        "send_to_contact",
        [1031],
        {"contact_id": 1, "message": "x"},
        "POST",
        "/dongle/1031/outgoing-contact-sms",
        {"data": {}},
        "model",
        "Sms",
        ["contact_id", "message"],
    ),
    (
        "sms",
        "reply",
        [1032],
        {"replied_to_sms_id": 1, "message": "x"},
        "POST",
        "/dongle/1032/reply-sms",
        {"data": {}},
        "model",
        "Sms",
        ["replied_to_sms_id", "message"],
    ),
    (
        "ussd",
        "delete_all",
        [1033],
        {},
        "DELETE",
        "/dongle/1033/ussds",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "sms",
        "list_threads",
        [],
        {},
        "GET",
        "/sms/thread",
        {"data": {"sms_threads": [{}], "total_count": 1}},
        "page",
        "SmsThread",
        [],
    ),
    (
        "contacts",
        "import_contacts",
        [],
        {"data": [{}]},
        "POST",
        "/contact/import",
        {"data": {}},
        "model",
        "ContactImportResult",
        ["data"],
    ),
    (
        "call_scenarios",
        "list",
        [],
        {},
        "GET",
        "/call-scenario",
        {"data": {"call_scenarios": [{}], "total_count": 1}},
        "page",
        "CallScenario",
        [],
    ),
    (
        "call_scenarios",
        "create",
        [],
        {"name": "x", "is_call_record": True, "dongle_id": 1, "call_scenario_type_id": 1, "tmp_file_id": "x"},
        "POST",
        "/call-scenario",
        {"data": {}},
        "model",
        "CallScenario",
        ["name", "is_call_record", "dongle_id", "call_scenario_type_id", "tmp_file_id"],
    ),
    ("call_scenarios", "get", [1038], {}, "GET", "/call-scenario/1038", {"data": {}}, "model", "CallScenario", []),
    ("call_scenarios", "update", [1039], {}, "PUT", "/call-scenario/1039", {"data": {}}, "model", "CallScenario", []),
    (
        "call_scenarios",
        "delete",
        [1040],
        {},
        "DELETE",
        "/call-scenario/1040",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "call_scenarios",
        "retry",
        [1041],
        {},
        "POST",
        "/call-scenario/1041/retry",
        {"data": {}},
        "model",
        "CallScenario",
        [],
    ),
    (
        "follow_up_sms_settings",
        "list",
        [],
        {},
        "GET",
        "/follow-up-sms-setting",
        {"data": {"follow_up_sms_settings": [{}], "total_count": 1}},
        "page",
        "FollowUpSmsSetting",
        [],
    ),
    (
        "follow_up_sms_settings",
        "create",
        [],
        {"dongle_id": 1, "name": "x", "text": "x"},
        "POST",
        "/follow-up-sms-setting",
        {"data": {}},
        "model",
        "FollowUpSmsSetting",
        ["dongle_id", "name", "text"],
    ),
    (
        "follow_up_sms_settings",
        "get",
        [1044],
        {},
        "GET",
        "/follow-up-sms-setting/1044",
        {"data": {}},
        "model",
        "FollowUpSmsSetting",
        [],
    ),
    (
        "follow_up_sms_settings",
        "update",
        [1045],
        {"dongle_id": 1, "name": "x", "text": "x"},
        "PUT",
        "/follow-up-sms-setting/1045",
        {"data": {}},
        "model",
        "FollowUpSmsSetting",
        ["dongle_id", "name", "text"],
    ),
    (
        "follow_up_sms_settings",
        "delete",
        [1046],
        {},
        "DELETE",
        "/follow-up-sms-setting/1046",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "dongles",
        "get_wifi_clients",
        [1047],
        {},
        "GET",
        "/dongle/1047/wifi/clients",
        {"data": {}},
        "model",
        "DongleWifiClientList",
        [],
    ),
    (
        "dongles",
        "enable_wifi",
        [1048],
        {},
        "POST",
        "/dongle/1048/wifi/enable",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "dongles",
        "disable_wifi",
        [1049],
        {},
        "POST",
        "/dongle/1049/wifi/disable",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "dongles",
        "set_wifi_credentials",
        [1050],
        {"hotspot_name": "x", "hotspot_password": "x"},
        "POST",
        "/dongle/1050/wifi/credentials",
        {"data": {"status": True}},
        "status",
        "bool",
        ["hotspot_name", "hotspot_password"],
    ),
    (
        "dongles",
        "enable_wifi_extender",
        [1051],
        {"ssid": "x", "password": "x", "wifi_extender_mode": 1},
        "POST",
        "/dongle/1051/wifi-extender/enable",
        {"data": {"status": True}},
        "status",
        "bool",
        ["ssid", "password", "wifi_extender_mode"],
    ),
    (
        "dongles",
        "disable_wifi_extender",
        [1052],
        {},
        "POST",
        "/dongle/1052/wifi-extender/disable",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "dongles",
        "scan_wifi_networks",
        [1053],
        {},
        "POST",
        "/dongle/1053/wifi-extender/networks",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "dongles",
        "update_offline_notification",
        [1054],
        {"is_enabled": True},
        "PUT",
        "/dongle/1054/setting/offline-notification",
        {"data": {"status": True}},
        "status",
        "bool",
        ["is_enabled"],
    ),
    (
        "dongles",
        "update_wifi_isolation",
        [1055],
        {"is_enabled": True},
        "PUT",
        "/dongle/1055/setting/wifi-isolation",
        {"data": {"status": True}},
        "status",
        "bool",
        ["is_enabled"],
    ),
    (
        "dongles",
        "update_usb_gateway",
        [1056],
        {"is_enabled": True},
        "PUT",
        "/dongle/1056/setting/usb-gateway",
        {"data": {"status": True}},
        "status",
        "bool",
        ["is_enabled"],
    ),
    (
        "dongles",
        "set_number",
        [1057],
        {"number": "x"},
        "PUT",
        "/dongle/1057/number",
        {"data": {"status": True}},
        "status",
        "bool",
        ["number"],
    ),
    (
        "public_vpn",
        "enable",
        [1058],
        {},
        "POST",
        "/dongle/1058/public-vpn/enable",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "public_vpn",
        "disable",
        [1059],
        {},
        "POST",
        "/dongle/1059/public-vpn/disable",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "public_vpn",
        "refresh_password",
        [1060],
        {},
        "POST",
        "/dongle/1060/public-vpn/refresh-password",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "public_vpn",
        "list_sessions",
        [],
        {},
        "GET",
        "/public-vpn/connect-session-list",
        {"data": {"connect_sessions": [{}]}},
        "list_key",
        "PublicVpnSession",
        [],
    ),
    (
        "socks_proxies",
        "list",
        [],
        {},
        "GET",
        "/dongle-socks-proxy",
        {"data": {"dongle_socks_proxies": [{}], "total_count": 1}},
        "page",
        "DongleSocksProxy",
        [],
    ),
    (
        "socks_proxies",
        "create",
        [],
        {"dongle_id": 1, "password": "x", "allowed_ips": ["x"]},
        "POST",
        "/dongle-socks-proxy",
        {"data": {}},
        "model",
        "DongleSocksProxy",
        ["dongle_id", "password", "allowed_ips"],
    ),
    (
        "socks_proxies",
        "get",
        [1064],
        {},
        "GET",
        "/dongle-socks-proxy/1064",
        {"data": {}},
        "model",
        "DongleSocksProxy",
        [],
    ),
    (
        "socks_proxies",
        "update",
        [1065],
        {"password": "x", "allowed_ips": ["x"]},
        "PUT",
        "/dongle-socks-proxy/1065",
        {"data": {}},
        "model",
        "DongleSocksProxy",
        ["password", "allowed_ips"],
    ),
    (
        "socks_proxies",
        "delete",
        [1066],
        {},
        "DELETE",
        "/dongle-socks-proxy/1066",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    ("files", "download", [1067], {}, "GET", "/file/1067", None, "bytes", "bytes", []),
    (
        "files",
        "download_tmp",
        ["ab/0123456789abcdef0123456789abcdef/greeting.wav"],
        {},
        "GET",
        "/file/tmp/ab/0123456789abcdef0123456789abcdef/greeting.wav",
        None,
        "bytes",
        "bytes",
        [],
    ),
    ("sms", "list", [], {}, "GET", "/sms", {"data": {"smses": [{}], "total_count": 1}}, "page", "Sms", []),
    ("dongles", "get", [1070], {}, "GET", "/dongle/1070", {"data": {}}, "model", "Dongle", []),
    ("dongles", "update", [1071], {}, "PUT", "/dongle/1071", {"data": {}}, "model", "Dongle", []),
    (
        "sms",
        "list_for_dongle",
        [1072],
        {},
        "GET",
        "/dongle/1072/sms",
        {"data": {"smses": [{}], "total_count": 1}},
        "page",
        "Sms",
        [],
    ),
    ("sms", "get", [1073, 1073], {}, "GET", "/dongle/1073/sms/1073", {"data": {}}, "model", "Sms", []),
    ("sms", "update", [1074, 1074], {}, "PUT", "/dongle/1074/sms/1074", {"data": {}}, "model", "Sms", []),
    ("sms", "delete", [1075, 1075], {}, "DELETE", "/dongle/1075/sms/1075", {"data": None}, "none", "None", []),
    ("calls", "create", [1076], {}, "POST", "/dongle/1076/call", {"data": {}}, "model", "Call", []),
    ("calls", "get", [1077, 1077], {}, "GET", "/dongle/1077/call/1077", {"data": {}}, "model", "Call", []),
    ("calls", "delete", [1078, 1078], {}, "DELETE", "/dongle/1078/call/1078", {"data": None}, "none", "None", []),
    (
        "dongles",
        "get_network_info",
        [1079],
        {},
        "POST",
        "/dongle/1079/mobile-network-info",
        {"data": {"result": {}}},
        "result",
        "DongleNetworkInfo",
        [],
    ),
    (
        "dongles",
        "get_sim_identifiers",
        [1080],
        {},
        "POST",
        "/dongle/1080/mobile-network-ids",
        {"data": {"result": {}}},
        "result",
        "DongleSimIdentifiers",
        [],
    ),
    ("sip_users", "list", [], {}, "GET", "/sip-user", {"data": {"pbx_sip_users": [{}]}}, "list_key", "PbxSipUser", []),
    ("sip_users", "get", [1082], {}, "GET", "/sip-user/1082", {"data": {}}, "model", "PbxSipUser", []),
    (
        "sip_accounts",
        "list",
        [],
        {},
        "GET",
        "/sip-account",
        {"data": {"sip_accounts": [{}]}},
        "list_key",
        "SipAccount",
        [],
    ),
    (
        "sip_accounts",
        "create",
        [],
        {"name": "x", "dongle_ids": [1]},
        "POST",
        "/sip-account",
        {"data": {}},
        "model",
        "SipAccount",
        ["name", "dongle_ids"],
    ),
    ("sip_accounts", "get", [1085], {}, "GET", "/sip-account/1085", {"data": {}}, "model", "SipAccount", []),
    ("sip_accounts", "update", [1086], {}, "PUT", "/sip-account/1086", {"data": {}}, "model", "SipAccount", []),
    (
        "sip_accounts",
        "delete",
        [1087],
        {},
        "DELETE",
        "/sip-account/1087",
        {"data": {"status": True}},
        "status",
        "bool",
        [],
    ),
    (
        "sip_accounts",
        "regenerate_password",
        [1088],
        {},
        "POST",
        "/sip-account/1088/password",
        {"data": {}},
        "model",
        "SipAccount",
        [],
    ),
    (
        "dongles",
        "list_statistics",
        [1089],
        {},
        "GET",
        "/dongle/1089/statistic",
        {"data": [{}]},
        "list_data",
        "DongleStatistic",
        [],
    ),
    (
        "files",
        "upload_tmp",
        [],
        {"file_base64": "x", "file_name": "x"},
        "POST",
        "/file/upload-tmp",
        {"data": {}},
        "model",
        "TmpFile",
        ["file_base64", "file_name", "scenario"],
    ),
    (
        "files",
        "generate_speech",
        [],
        {"text": "x", "voice": "onyx", "language": "en-GB"},
        "POST",
        "/file/generate-speech",
        {"data": {}},
        "model",
        "TmpFile",
        ["text", "voice", "language"],
    ),
    ("pricing", "get", [], {}, "GET", "/pricing", {"data": {}}, "model", "Pricing", []),
    ("webhooks", "get", [], {}, "GET", "/organization/webhook", {"data": {}}, "model", "OrganizationWebhook", []),
    (
        "webhooks",
        "set",
        [],
        {"url": "x"},
        "PUT",
        "/organization/webhook",
        {"data": {}},
        "model",
        "OrganizationWebhook",
        ["url"],
    ),
    ("webhooks", "delete", [], {}, "DELETE", "/organization/webhook", {"data": {}}, "model", "OrganizationWebhook", []),
    (
        "webhooks",
        "get_signing_secret",
        [],
        {},
        "GET",
        "/organization/signing-secret",
        {"data": {}},
        "model",
        "OrganizationSigningSecret",
        [],
    ),
    (
        "webhooks",
        "rotate_signing_secret",
        [],
        {},
        "POST",
        "/organization/signing-secret",
        {"data": {}},
        "model",
        "OrganizationSigningSecret",
        [],
    ),
    (
        "webhooks",
        "delete_signing_secret",
        [],
        {},
        "DELETE",
        "/organization/signing-secret",
        {"data": {}},
        "model",
        "OrganizationSigningSecret",
        [],
    ),
]

# Operations with `security: []`: they need no API key.
KEYLESS = {("pricing", "get")}

# Operations with `deprecated: true`: every call emits DeprecationWarning.
DEPRECATED = {("mailings", "create")}


def _warns(resource: str, method: str) -> ContextManager[Any]:
    if (resource, method) in DEPRECATED:
        return pytest.warns(DeprecationWarning, match=rf"^{resource}\.{method}\(\) is deprecated")
    return contextlib.nullcontext()


def _check_result(result: Any, kind: str, expect: str) -> None:
    model = getattr(types, expect, None)
    if kind == "page":
        assert isinstance(result, (SyncPage, AsyncPage))
        assert result.total_count == 1 and len(result.items) == 1
        if model is not None:
            assert isinstance(result.items[0], model)
    elif kind in ("list_data", "list_key"):
        assert isinstance(result, list) and len(result) == 1
        if model is not None:
            assert isinstance(result[0], model)
    elif kind == "status":
        assert result is True
    elif kind == "none":
        assert result is None
    elif kind == "bytes":
        assert result == b"\x00\x01"
    elif model is not None:
        assert isinstance(result, model)


def _route(http_method: str, path: str, response: Optional[Dict[str, Any]]) -> respx.Route:
    route = respx.route(method=http_method, host="api.example.test", path="/react_api" + path)
    if response is None:
        return route.mock(return_value=httpx.Response(200, content=b"\x00\x01"))
    return route.mock(return_value=httpx.Response(200, json=response))


def _check_request(route: respx.Route, body_keys: List[str]) -> None:
    assert route.call_count == 1
    request = route.calls.last.request
    assert request.headers["auth-key"] == "test-key"
    if body_keys:
        sent = json.loads(request.content)
        assert set(body_keys) <= set(sent)


@pytest.mark.parametrize(
    "resource, method, args, kwargs, http_method, path, response, kind, expect, body_keys",
    CASES,
    ids=[f"{c[0]}.{c[1]}" for c in CASES],
)
@respx.mock
def test_sync(
    resource: str,
    method: str,
    args: List[Any],
    kwargs: Dict[str, Any],
    http_method: str,
    path: str,
    response: Optional[Dict[str, Any]],
    kind: str,
    expect: str,
    body_keys: List[str],
) -> None:
    route = _route(http_method, path, response)
    client = Teleleo(api_key="test-key", base_url=BASE_URL, max_retries=0)
    with _warns(resource, method):
        result = getattr(getattr(client, resource), method)(*args, **kwargs)
    _check_request(route, body_keys)
    _check_result(result, kind, expect)


@pytest.mark.parametrize(
    "resource, method, args, kwargs, http_method, path, response, kind, expect, body_keys",
    CASES,
    ids=[f"{c[0]}.{c[1]}" for c in CASES],
)
@respx.mock
async def test_async(
    resource: str,
    method: str,
    args: List[Any],
    kwargs: Dict[str, Any],
    http_method: str,
    path: str,
    response: Optional[Dict[str, Any]],
    kind: str,
    expect: str,
    body_keys: List[str],
) -> None:
    route = _route(http_method, path, response)
    client = AsyncTeleleo(api_key="test-key", base_url=BASE_URL, max_retries=0)
    with _warns(resource, method):
        result = await getattr(getattr(client, resource), method)(*args, **kwargs)
    _check_request(route, body_keys)
    _check_result(result, kind, expect)


@pytest.mark.parametrize(
    "resource, method, args, kwargs, http_method, path, response, kind, expect, body_keys",
    CASES,
    ids=[f"{c[0]}.{c[1]}" for c in CASES],
)
@respx.mock
def test_sync_without_key(
    resource: str,
    method: str,
    args: List[Any],
    kwargs: Dict[str, Any],
    http_method: str,
    path: str,
    response: Optional[Dict[str, Any]],
    kind: str,
    expect: str,
    body_keys: List[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("TELELEO_API_KEY", raising=False)
    route = _route(http_method, path, response)
    client = Teleleo(base_url=BASE_URL, max_retries=0)
    if (resource, method) in KEYLESS:
        with _warns(resource, method):
            result = getattr(getattr(client, resource), method)(*args, **kwargs)
        assert route.call_count == 1 and "auth-key" not in route.calls.last.request.headers
        _check_result(result, kind, expect)
    else:
        with _warns(resource, method), pytest.raises(TeleleoError, match="needs an API key"):
            getattr(getattr(client, resource), method)(*args, **kwargs)
        assert route.call_count == 0


@pytest.mark.parametrize(
    "resource, method, args, kwargs, http_method, path, response, kind, expect, body_keys",
    CASES,
    ids=[f"{c[0]}.{c[1]}" for c in CASES],
)
@respx.mock
async def test_async_without_key(
    resource: str,
    method: str,
    args: List[Any],
    kwargs: Dict[str, Any],
    http_method: str,
    path: str,
    response: Optional[Dict[str, Any]],
    kind: str,
    expect: str,
    body_keys: List[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("TELELEO_API_KEY", raising=False)
    route = _route(http_method, path, response)
    client = AsyncTeleleo(base_url=BASE_URL, max_retries=0)
    if (resource, method) in KEYLESS:
        with _warns(resource, method):
            result = await getattr(getattr(client, resource), method)(*args, **kwargs)
        assert route.call_count == 1 and "auth-key" not in route.calls.last.request.headers
        _check_result(result, kind, expect)
    else:
        with _warns(resource, method), pytest.raises(TeleleoError, match="needs an API key"):
            await getattr(getattr(client, resource), method)(*args, **kwargs)
        assert route.call_count == 0


def test_every_operation_is_covered() -> None:
    assert len(CASES) == 99
