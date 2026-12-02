from __future__ import annotations

import datetime as dt
import json
import warnings
from typing import Any, Dict, List, Optional

import httpx
import pytest
import respx

import teleleo
from teleleo import AsyncTeleleo, Teleleo
from teleleo.types import PlanCatalog, Pricing, SmsType

BASE_URL = "https://api.example.test/react_api"


@pytest.fixture
def client() -> Teleleo:
    return Teleleo(api_key="test-key", base_url=BASE_URL, max_retries=2)


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch: pytest.MonkeyPatch) -> List[float]:
    delays: List[float] = []

    async def fake_async_sleep(seconds: float) -> None:
        delays.append(seconds)

    monkeypatch.setattr("teleleo._base_client.time.sleep", lambda s: delays.append(s))
    monkeypatch.setattr("teleleo._base_client.asyncio.sleep", fake_async_sleep)
    return delays


# --------------------------------------------------------------------------------------------- configuration


def test_api_key_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TELELEO_API_KEY", "env-key")
    monkeypatch.delenv("TELELEO_BASE_URL", raising=False)
    client = Teleleo()
    assert client.api_key == "env-key"
    assert client.base_url == "https://app.teleleo.com/react_api"


@respx.mock
def test_missing_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TELELEO_API_KEY", raising=False)
    route = respx.get(f"{BASE_URL}/dongle").mock(return_value=httpx.Response(200, json={"data": {"dongles": []}}))
    client = Teleleo(base_url=BASE_URL)  # allowed: pricing.get() and plans.get_catalog() need no key
    assert client.api_key is None
    with pytest.raises(teleleo.TeleleoError, match="GET /dongle needs an API key.*TELELEO_API_KEY"):
        client.dongles.list()
    assert route.call_count == 0  # refused before anything is sent
    assert client.with_options(api_key="later-key").api_key == "later-key"


def test_empty_api_key_is_no_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TELELEO_API_KEY", "")
    assert Teleleo().api_key is None
    assert Teleleo(api_key="").api_key is None


@respx.mock
def test_api_key_in_default_headers(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TELELEO_API_KEY", raising=False)
    route = respx.get(f"{BASE_URL}/dongle/1").mock(return_value=httpx.Response(200, json={"data": {"dongle_id": 1}}))
    client = Teleleo(base_url=BASE_URL, default_headers={"auth-key": "header-key"})
    assert client.dongles.get(1).dongle_id == 1
    assert route.calls.last.request.headers["auth-key"] == "header-key"


def test_base_url_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TELELEO_BASE_URL", "https://api.teleleo.example/v1/")
    client = Teleleo(api_key="k")
    assert client.base_url == "https://api.teleleo.example/v1"


@respx.mock
def test_headers(client: Teleleo) -> None:
    route = respx.get(f"{BASE_URL}/dongle").mock(return_value=httpx.Response(200, json={"data": {"dongles": []}}))
    client.with_options(default_headers={"X-Trace": "1"}).dongles.list()
    request = route.calls.last.request
    assert request.headers["auth-key"] == "test-key"
    assert request.headers["accept"] == "application/json"
    assert request.headers["user-agent"] == f"teleleo-python/{teleleo.__version__}"
    assert request.headers["x-trace"] == "1"


# --------------------------------------------------------------------------------------------- request encoding


@respx.mock
def test_query_encoding(client: Teleleo) -> None:
    route = respx.get(f"{BASE_URL}/sms").mock(
        return_value=httpx.Response(200, json={"data": {"smses": [], "total_count": 0}})
    )
    since = dt.datetime(2026, 11, 9, 15, 42, tzinfo=dt.timezone(dt.timedelta(hours=3)))
    client.sms.list(
        sms_type_ids=(t for t in [SmsType.INCOMING, 5]),
        dongle_ids=[7],
        from_=since,
        to="2026-11-10 00:00:00",
        limit=10,
        extra_query={"custom": True},
    )
    params = route.calls.last.request.url.params
    assert params.get_list("sms_type_ids[]") == ["2", "5"]
    assert params.get_list("dongle_ids[]") == ["7"]
    assert params["from"] == "2026-11-09 12:42:00"
    assert params["to"] == "2026-11-10 00:00:00"
    assert params["limit"] == "10"
    assert params["custom"] == "1"
    assert "page" not in params


@respx.mock
def test_body_encoding(client: Teleleo) -> None:
    route = respx.put(f"{BASE_URL}/dongle/5/sms/9").mock(return_value=httpx.Response(200, json={"data": {}}))
    client.sms.update(5, 9, message="hi", new_dongle_id=6, scheduled_at=None, extra_body={"x": 1})
    assert json.loads(route.calls.last.request.content) == {
        "message": "hi",
        "dongle_id": 6,
        "scheduled_at": None,
        "x": 1,
    }


@respx.mock
def test_datetime_in_body(client: Teleleo) -> None:
    route = respx.post(f"{BASE_URL}/dongle/5/outgoing-sms").mock(return_value=httpx.Response(200, json={"data": {}}))
    client.sms.send(5, number="+447700900123", message="hi", scheduled_at=dt.datetime(2026, 12, 1, 8, 30))
    assert json.loads(route.calls.last.request.content)["scheduled_at"] == "2026-12-01 08:30:00"


@respx.mock
def test_tmp_file_id_keeps_slashes(client: Teleleo) -> None:
    file_id = "ab/0123456789abcdef0123456789abcdef/hello world.wav"
    route = respx.get(url__regex=r".*/file/tmp/.*").mock(return_value=httpx.Response(200, content=b"RIFF"))
    assert client.files.download_tmp(file_id) == b"RIFF"
    assert route.calls.last.request.url.raw_path == (
        b"/react_api/file/tmp/ab/0123456789abcdef0123456789abcdef/hello%20world.wav"
    )


def test_path_param_is_escaped(client: Teleleo) -> None:
    with respx.mock() as mock:
        route = mock.get(url__regex=r".*/contact/.*").mock(return_value=httpx.Response(200, json={"data": {}}))
        client.contacts.get("1/../2")  # type: ignore[arg-type]
        assert route.calls.last.request.url.raw_path == b"/react_api/contact/1%2F..%2F2"


# --------------------------------------------------------------------------------------------- errors


def _error(status: int, body: Any) -> httpx.Response:
    if isinstance(body, (dict, list)) or (isinstance(body, str) and body.startswith('"')):
        return httpx.Response(status, json=body if not isinstance(body, str) else json.loads(body))
    return httpx.Response(status, text=body, headers={"content-type": "text/html"})


@pytest.mark.parametrize(
    "status, body, exc, error_message, details",
    [
        (
            400,
            {
                "is_successful": False,
                "code": 400,
                "error_message": "REQUEST_VALIDATION_EXCEPTION",
                "error_details": ["limit: must be at most 1000"],
                "request_id": "r-1",
            },
            teleleo.BadRequestError,
            "REQUEST_VALIDATION_EXCEPTION",
            ["limit: must be at most 1000"],
        ),
        (
            400,
            {"is_successful": False, "error_message": "CONTACT_NOT_FOUND_EXCEPTION", "error_details": None},
            teleleo.NotFoundError,
            "CONTACT_NOT_FOUND_EXCEPTION",
            [],
        ),
        (
            400,
            {"is_successful": False, "code": 400, "error_message": "Bad request", "error_message_detail": None},
            teleleo.BadRequestError,
            "Bad request",
            [],
        ),
        (
            400,
            {
                "is_successful": False,
                "code": 400,
                "error_message": "BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE",
            },
            teleleo.BadRequestError,
            "BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE",
            [],
        ),
        (404, {"error_message": "ROUTE_NOT_FOUND"}, teleleo.NotFoundError, "ROUTE_NOT_FOUND", []),
        (401, {"error_message": "UNAUTHORIZED"}, teleleo.AuthenticationError, "UNAUTHORIZED", []),
        (403, {"error_message": "PUBLIC_API_ROUTE_FORBIDDEN"}, teleleo.PermissionDeniedError, None, []),
        (405, '"Error 405"', teleleo.APIStatusError, None, ["Error 405"]),
        (409, {"error_message": "CONFLICT"}, teleleo.ConflictError, "CONFLICT", []),
        (
            429,
            {"error_message": "ORGANIZATION_API_KEY_RATE_LIMIT_EXCEEDED"},
            teleleo.RateLimitError,
            "ORGANIZATION_API_KEY_RATE_LIMIT_EXCEEDED",
            [],
        ),
        (429, {"error_message": "RATE_LIMIT_EXCEEDED"}, teleleo.RateLimitError, "RATE_LIMIT_EXCEEDED", []),
        (500, "<html>oops</html>", teleleo.InternalServerError, None, []),
        (
            503,
            {"is_successful": False, "code": 503, "error_message": "PLAN_CATALOG_UNAVAILABLE"},
            teleleo.InternalServerError,
            "PLAN_CATALOG_UNAVAILABLE",
            [],
        ),
        (
            503,
            {"is_successful": False, "code": 503, "error_message": "PRICING_UNAVAILABLE"},
            teleleo.InternalServerError,
            "PRICING_UNAVAILABLE",
            [],
        ),
    ],
)
@respx.mock
def test_error_mapping(status: int, body: Any, exc: type, error_message: Any, details: List[str]) -> None:
    client = Teleleo(api_key="k", base_url=BASE_URL, max_retries=0)
    respx.get(f"{BASE_URL}/contact/1").mock(return_value=_error(status, body))
    with pytest.raises(exc) as info:
        client.contacts.get(1)
    err = info.value
    assert isinstance(err, teleleo.APIStatusError)
    assert err.status_code == status
    if error_message is not None:
        assert err.error_message == error_message
    assert err.error_details == details


@respx.mock
def test_error_message_text(client: Teleleo) -> None:
    respx.get(f"{BASE_URL}/contact/1").mock(
        return_value=httpx.Response(
            400,
            json={
                "is_successful": False,
                "code": 400,
                "error_message": "CONTACT_NOT_FOUND_EXCEPTION",
                "error_details": ["Contact not found"],
                "request_id": "abc",
            },
        )
    )
    with pytest.raises(teleleo.NotFoundError) as info:
        client.contacts.get(1)
    assert str(info.value) == "Error code: 400 - CONTACT_NOT_FOUND_EXCEPTION: Contact not found (request_id: abc)"
    assert info.value.request_id == "abc"


@respx.mock
def test_success_with_html_body(client: Teleleo) -> None:
    respx.get(f"{BASE_URL}/contact/1").mock(
        return_value=httpx.Response(200, text="<html></html>", headers={"content-type": "text/html"})
    )
    with pytest.raises(teleleo.APIResponseValidationError, match="Expected a JSON answer"):
        client.contacts.get(1)


# --------------------------------------------------------------------------------------------- retries


@respx.mock
def test_get_is_retried(client: Teleleo, no_sleep: List[float]) -> None:
    route = respx.get(f"{BASE_URL}/dongle/1").mock(
        side_effect=[
            httpx.Response(503),
            httpx.Response(429, headers={"retry-after": "2"}),
            httpx.Response(200, json={"data": {"dongle_id": 1}}),
        ]
    )
    assert client.dongles.get(1).dongle_id == 1
    assert route.call_count == 3
    assert no_sleep[1] == 2.0


@respx.mock
def test_post_is_not_retried_on_503(client: Teleleo) -> None:
    route = respx.post(f"{BASE_URL}/dongle/1/outgoing-sms").mock(return_value=httpx.Response(503))
    with pytest.raises(teleleo.InternalServerError):
        client.sms.send(1, number="+447700900123", message="hi")
    assert route.call_count == 1


@respx.mock
def test_post_is_retried_on_429(client: Teleleo) -> None:
    route = respx.post(f"{BASE_URL}/dongle/1/outgoing-sms").mock(
        side_effect=[httpx.Response(429), httpx.Response(200, json={"data": {"sms_id": 3}})]
    )
    assert client.sms.send(1, number="+447700900123", message="hi").sms_id == 3
    assert route.call_count == 2


# The organization API key has its own limit; the legacy user key spends the request budget of its owner.
@pytest.mark.parametrize("code", ["ORGANIZATION_API_KEY_RATE_LIMIT_EXCEEDED", "RATE_LIMIT_EXCEEDED"])
@respx.mock
def test_rate_limit_waits_for_retry_after_then_raises(client: Teleleo, no_sleep: List[float], code: str) -> None:
    route = respx.post(f"{BASE_URL}/dongle/1/outgoing-sms").mock(
        return_value=httpx.Response(
            429,
            headers={"retry-after": "17"},
            json={"is_successful": False, "code": 429, "error_message": code},
        )
    )
    with pytest.raises(teleleo.RateLimitError) as info:
        client.sms.send(1, number="+447700900123", message="hi")
    assert route.call_count == 3
    assert no_sleep == [17.0, 17.0]
    assert info.value.error_message == code
    assert info.value.response.headers["retry-after"] == "17"


@respx.mock
def test_post_is_retried_when_not_sent(client: Teleleo) -> None:
    route = respx.post(f"{BASE_URL}/dongle/1/reboot").mock(
        side_effect=[httpx.ConnectError("refused"), httpx.Response(200, json={"data": {"status": True}})]
    )
    assert client.dongles.reboot(1) is True
    assert route.call_count == 2


@respx.mock
def test_post_is_not_retried_after_read_timeout(client: Teleleo) -> None:
    route = respx.post(f"{BASE_URL}/dongle/1/reboot").mock(side_effect=httpx.ReadTimeout("slow"))
    with pytest.raises(teleleo.APITimeoutError):
        client.dongles.reboot(1)
    assert route.call_count == 1


@respx.mock
def test_retries_give_up(client: Teleleo) -> None:
    route = respx.get(f"{BASE_URL}/dongle/1").mock(side_effect=httpx.ConnectError("refused"))
    with pytest.raises(teleleo.APIConnectionError):
        client.dongles.get(1)
    assert route.call_count == 3


@respx.mock
def test_500_is_not_retried(client: Teleleo) -> None:
    route = respx.get(f"{BASE_URL}/dongle/1").mock(return_value=httpx.Response(500, json={"error_message": "X"}))
    with pytest.raises(teleleo.InternalServerError):
        client.dongles.get(1)
    assert route.call_count == 1


# --------------------------------------------------------------------------------------------- pricing

PRICING = {
    "subscriptions": [
        {
            "id": "monthly",
            "name": "Mensual",
            "period_type": "month",
            "period": 1,
            "prices": {"GBP": "10.00", "EUR": "12.00"},
        }
    ],
    "products": [
        {
            "id": "teleleo-modem-6-months",
            "name": "Teleleo Modem + 6 meses",
            "prices": {"GBP": "75.00"},
            "trial": {"period_type": "day", "period": 30},
            "prepaid": {"period_type": "month", "period": 6},
            "url": "https://teleleo.com/products/teleleo-modem-6-months",
            "is_available": True,
        },
        {
            "id": "teleleo-modem-lifetime",
            "name": "Teleleo Modem de por vida",
            "prices": {"GBP": "199.00", "EUR": "229.00"},
            "trial": None,
            "prepaid": {"period_type": "lifetime", "period": None},
            "url": "https://teleleo.com/products/teleleo-modem-lifetime",
            "is_available": False,
        },
    ],
    "features": [{"id": "own_number", "text": "Llamadas y SMS con el número de tu SIM"}],
}


def _pricing_error(status: int, code: str, headers: Optional[Dict[str, str]] = None) -> httpx.Response:
    return httpx.Response(status, headers=headers, json={"is_successful": False, "code": status, "error_message": code})


@respx.mock
def test_pricing_without_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TELELEO_API_KEY", raising=False)
    route = respx.get(f"{BASE_URL}/pricing").mock(return_value=httpx.Response(200, json={"data": PRICING}))
    with warnings.catch_warnings():
        warnings.simplefilter("error")  # pricing.get() is not deprecated
        pricing = Teleleo(base_url=BASE_URL).pricing.get(site="ai", lang="es")
    request = route.calls.last.request
    assert "auth-key" not in request.headers
    assert dict(request.url.params) == {"site": "ai", "lang": "es"}
    assert isinstance(pricing, Pricing)
    monthly = pricing.subscriptions[0]
    assert monthly.id == "monthly" and monthly.name == "Mensual" and monthly.period_type == "month"
    assert monthly.prices.GBP == "10.00" and monthly.prices.EUR == "12.00"  # decimal strings, no float rounding
    months, lifetime = pricing.products
    assert months.prices.GBP == "75.00" and months.prices.EUR is None  # a currency without a price is left out
    assert months.prices.to_dict() == {"GBP": "75.00"}
    assert months.trial is not None and (months.trial.period_type, months.trial.period) == ("day", 30)
    assert months.prepaid is not None and (months.prepaid.period_type, months.prepaid.period) == ("month", 6)
    assert lifetime.trial is None and lifetime.is_available is False
    assert (
        lifetime.prepaid is not None and lifetime.prepaid.period_type == "lifetime" and lifetime.prepaid.period is None
    )
    assert pricing.features[0].id == "own_number"


@respx.mock
def test_pricing_defaults_and_key(client: Teleleo) -> None:
    route = respx.get(f"{BASE_URL}/pricing").mock(return_value=httpx.Response(200, json={"data": PRICING}))
    client.pricing.get()
    request = route.calls.last.request
    assert "site" not in request.url.params and "lang" not in request.url.params  # the API defaults to main and en
    assert request.headers["auth-key"] == "test-key"  # a key the client has is still sent


@respx.mock
def test_pricing_invalid_key(client: Teleleo) -> None:
    respx.get(f"{BASE_URL}/pricing").mock(return_value=_pricing_error(401, "UNAUTHORIZED_EXCEPTION"))
    with pytest.raises(teleleo.AuthenticationError):
        client.pricing.get()


@pytest.mark.parametrize(
    "kwargs, code",
    [
        ({"site": "shop"}, "PRICING_SITE_NOT_SUPPORTED"),
        ({"lang": "zh-cn"}, "PRICING_LANGUAGE_NOT_SUPPORTED"),
    ],
)
@respx.mock
def test_pricing_not_supported(client: Teleleo, kwargs: Dict[str, str], code: str) -> None:
    route = respx.get(f"{BASE_URL}/pricing").mock(return_value=_pricing_error(400, code))
    with pytest.raises(teleleo.BadRequestError) as info:
        client.pricing.get(**kwargs)  # type: ignore[arg-type]
    assert info.value.error_message == code
    assert dict(route.calls.last.request.url.params) == kwargs
    assert route.call_count == 1  # a 400 is not repeated


@respx.mock
def test_pricing_unavailable_waits_for_retry_after(client: Teleleo, no_sleep: List[float]) -> None:
    route = respx.get(f"{BASE_URL}/pricing").mock(
        side_effect=[
            _pricing_error(503, "PRICING_UNAVAILABLE", {"retry-after": "30"}),
            httpx.Response(200, json={"data": PRICING}),
        ]
    )
    assert client.pricing.get().subscriptions[0].id == "monthly"
    assert route.call_count == 2
    assert no_sleep == [30.0]


@respx.mock
def test_pricing_unavailable_raises_when_retries_are_spent(client: Teleleo, no_sleep: List[float]) -> None:
    route = respx.get(f"{BASE_URL}/pricing").mock(
        side_effect=lambda request: _pricing_error(503, "PRICING_UNAVAILABLE", {"retry-after": "30"})
    )
    with pytest.raises(teleleo.InternalServerError) as info:
        client.pricing.get()
    assert route.call_count == 3
    assert no_sleep == [30.0, 30.0]
    assert info.value.status_code == 503
    assert info.value.error_message == "PRICING_UNAVAILABLE"
    assert info.value.response.headers["retry-after"] == "30"


@respx.mock
def test_copy_of_keyless_client_stays_keyless(monkeypatch: pytest.MonkeyPatch) -> None:
    route = respx.get(f"{BASE_URL}/pricing").mock(return_value=httpx.Response(200, json={"data": PRICING}))
    monkeypatch.delenv("TELELEO_API_KEY", raising=False)
    from_env = Teleleo(base_url=BASE_URL)  # no key in the environment
    monkeypatch.setenv("TELELEO_API_KEY", "env-key")
    explicit = Teleleo(api_key="", base_url=BASE_URL)  # no key on purpose, although TELELEO_API_KEY is set
    assert from_env.api_key is None and explicit.api_key is None
    for client in (from_env, explicit):
        copy = client.with_options(timeout=5, max_retries=0)
        assert copy.api_key is None  # TELELEO_API_KEY is not read again for a copy
        copy.pricing.get()
        assert "auth-key" not in route.calls.last.request.headers
        with pytest.raises(teleleo.TeleleoError, match="needs an API key"):
            copy.dongles.get(1)
        assert client.with_options(api_key="later-key").api_key == "later-key"


async def test_async_copy_of_keyless_client_stays_keyless(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TELELEO_API_KEY", "env-key")
    client = AsyncTeleleo(api_key="", base_url=BASE_URL)
    copy = client.with_options(max_retries=0)
    assert client.api_key is None and copy.api_key is None
    with pytest.raises(teleleo.TeleleoError, match="needs an API key"):
        await copy.dongles.get(1)
    assert client.with_options(api_key="later-key").api_key == "later-key"


# --------------------------------------------------------------------------------------------- plans (deprecated)

# The answer of GET /plan since API 1.4.1 for currency=EUR: no currency of the answer, prices of every currency,
# price null where the item has no EUR price, the trial of a new modem.
PLAN_CATALOG = {
    "subscriptions": [
        {
            "plan": "monthly",
            "name": "Monthly",
            "period_type": "month",
            "period": 1,
            "price": "12.00",
            "prices": [{"currency": "GBP", "value": 10}, {"currency": "EUR", "value": 12}],
            "features": ["SMS and calls of your SIM from the web and the app"],
        }
    ],
    "products": [
        {
            "handle": "teleleo-modem",
            "title": "Teleleo Modem",
            "price": None,
            "prices": [{"currency": "GBP", "value": 35}],
            "subscription_months": None,
            "features": [],
            "url": "https://teleleo.com/products/teleleo-modem",
            "is_available": True,
        }
    ],
    "trial": {"period_type": "day", "period": 30},
    "updated_at": "2026-11-30 21:00:00",
}


def _deprecated() -> Any:
    return pytest.warns(DeprecationWarning, match=r"^plans\.get_catalog\(\) is deprecated\. Use pricing\.get\(\)")


@respx.mock
def test_plans_is_deprecated(client: Teleleo) -> None:
    respx.get(f"{BASE_URL}/plan").mock(return_value=httpx.Response(200, json={"data": PLAN_CATALOG}))
    with _deprecated() as record:
        client.plans.get_catalog()
    assert len(record) == 1
    assert record[0].filename == __file__  # the warning points at the caller
    assert "GET /plan is removed in Teleleo API v2, not before 2027-03-10" in str(record[0].message)


@respx.mock
def test_plans_without_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TELELEO_API_KEY", raising=False)
    route = respx.get(f"{BASE_URL}/plan").mock(return_value=httpx.Response(200, json={"data": PLAN_CATALOG}))
    with _deprecated():
        catalog = Teleleo(base_url=BASE_URL).plans.get_catalog(currency="EUR")
    request = route.calls.last.request
    assert "auth-key" not in request.headers
    assert request.url.params["currency"] == "EUR"
    assert isinstance(catalog, PlanCatalog)
    assert catalog.currency is None  # removed from the API in 1.4.1; reading it does not raise
    subscription, product = catalog.subscriptions[0], catalog.products[0]
    assert subscription.price == "12.00"  # the deprecated price stays a decimal string
    assert [(p.currency, p.value) for p in subscription.prices] == [("GBP", 10.0), ("EUR", 12.0)]
    assert product.price is None  # no EUR price for this product
    assert product.prices[0].currency == "GBP" and product.prices[0].value == 35.0
    assert product.handle == "teleleo-modem" and product.subscription_months is None
    assert (catalog.trial.period_type, catalog.trial.period) == ("day", 30)
    assert catalog.updated_at == dt.datetime(2026, 11, 30, 21, tzinfo=dt.timezone.utc)


@respx.mock
def test_plans_default_currency_and_key(client: Teleleo) -> None:
    route = respx.get(f"{BASE_URL}/plan").mock(return_value=httpx.Response(200, json={"data": PLAN_CATALOG}))
    with _deprecated():
        client.plans.get_catalog()
    request = route.calls.last.request
    assert "currency" not in request.url.params  # the API defaults to GBP
    assert request.headers["auth-key"] == "test-key"  # a key the client has is still sent


@respx.mock
def test_plans_invalid_key(client: Teleleo) -> None:
    respx.get(f"{BASE_URL}/plan").mock(
        return_value=httpx.Response(401, json={"is_successful": False, "error_message": "UNAUTHORIZED_EXCEPTION"})
    )
    with _deprecated(), pytest.raises(teleleo.AuthenticationError):
        client.plans.get_catalog()


@respx.mock
def test_plans_currency_not_supported(client: Teleleo) -> None:
    route = respx.get(f"{BASE_URL}/plan").mock(
        return_value=httpx.Response(
            400, json={"is_successful": False, "code": 400, "error_message": "PLAN_CURRENCY_NOT_SUPPORTED"}
        )
    )
    with _deprecated(), pytest.raises(teleleo.BadRequestError) as info:
        client.plans.get_catalog(currency="USD")  # type: ignore[arg-type]
    assert info.value.error_message == "PLAN_CURRENCY_NOT_SUPPORTED"
    assert route.calls.last.request.url.params["currency"] == "USD"
    assert route.call_count == 1  # a 400 is not repeated


def _plans_unavailable() -> httpx.Response:
    return httpx.Response(
        503,
        headers={"retry-after": "30"},
        json={"is_successful": False, "code": 503, "error_message": "PLAN_CATALOG_UNAVAILABLE"},
    )


@respx.mock
def test_plans_unavailable_waits_for_retry_after(client: Teleleo, no_sleep: List[float]) -> None:
    route = respx.get(f"{BASE_URL}/plan").mock(
        side_effect=[_plans_unavailable(), httpx.Response(200, json={"data": PLAN_CATALOG})]
    )
    with _deprecated():
        assert client.plans.get_catalog().trial.period == 30
    assert route.call_count == 2
    assert no_sleep == [30.0]


@respx.mock
def test_plans_unavailable_raises_when_retries_are_spent(client: Teleleo, no_sleep: List[float]) -> None:
    route = respx.get(f"{BASE_URL}/plan").mock(side_effect=lambda request: _plans_unavailable())
    with _deprecated(), pytest.raises(teleleo.InternalServerError) as info:
        client.plans.get_catalog()
    assert route.call_count == 3
    assert no_sleep == [30.0, 30.0]
    assert info.value.status_code == 503
    assert info.value.error_message == "PLAN_CATALOG_UNAVAILABLE"
    assert info.value.response.headers["retry-after"] == "30"


# --------------------------------------------------------------------------------------------- async


@respx.mock
async def test_async_client() -> None:
    respx.get(f"{BASE_URL}/dongle/1").mock(
        side_effect=[httpx.Response(502), httpx.Response(200, json={"data": {"dongle_id": 1, "name": "A"}})]
    )
    respx.get(f"{BASE_URL}/contact/2").mock(
        return_value=httpx.Response(400, json={"error_message": "CONTACT_NOT_FOUND_EXCEPTION"})
    )
    async with AsyncTeleleo(api_key="k", base_url=BASE_URL) as client:
        dongle = await client.dongles.get(1)
        assert dongle.name == "A"
        with pytest.raises(teleleo.NotFoundError):
            await client.contacts.get(2)


@respx.mock
async def test_async_rate_limit_waits_for_retry_after(no_sleep: List[float]) -> None:
    route = respx.get(f"{BASE_URL}/dongle/1").mock(
        side_effect=[
            httpx.Response(429, headers={"retry-after": "5"}, json={"error_message": "X"}),
            httpx.Response(200, json={"data": {"dongle_id": 1}}),
        ]
    )
    async with AsyncTeleleo(api_key="k", base_url=BASE_URL) as client:
        assert (await client.dongles.get(1)).dongle_id == 1
    assert route.call_count == 2
    assert no_sleep == [5.0]


@respx.mock
async def test_async_plans_without_key(monkeypatch: pytest.MonkeyPatch, no_sleep: List[float]) -> None:
    monkeypatch.delenv("TELELEO_API_KEY", raising=False)
    route = respx.get(f"{BASE_URL}/plan").mock(
        side_effect=[_plans_unavailable(), httpx.Response(200, json={"data": PLAN_CATALOG})]
    )
    async with AsyncTeleleo(base_url=BASE_URL) as client:
        with _deprecated() as record:
            catalog = await client.plans.get_catalog(currency="EUR")
        assert record[0].filename == __file__  # the warning of a coroutine points at the caller too
        with pytest.raises(teleleo.TeleleoError, match="needs an API key"):
            await client.dongles.get(1)
    assert catalog.products[0].handle == "teleleo-modem"
    assert route.call_count == 2 and no_sleep == [30.0]
    assert all("auth-key" not in call.request.headers for call in route.calls)


@respx.mock
async def test_async_pricing_without_key(monkeypatch: pytest.MonkeyPatch, no_sleep: List[float]) -> None:
    monkeypatch.delenv("TELELEO_API_KEY", raising=False)
    route = respx.get(f"{BASE_URL}/pricing").mock(
        side_effect=[
            _pricing_error(503, "PRICING_UNAVAILABLE", {"retry-after": "30"}),
            httpx.Response(200, json={"data": PRICING}),
        ]
    )
    async with AsyncTeleleo(base_url=BASE_URL) as client:
        pricing = await client.pricing.get(lang="zh-CN")
    assert isinstance(pricing, Pricing) and pricing.products[1].id == "teleleo-modem-lifetime"
    assert route.calls.last.request.url.params["lang"] == "zh-CN"
    assert route.call_count == 2 and no_sleep == [30.0]
    assert all("auth-key" not in call.request.headers for call in route.calls)


def test_with_options_shares_connection_pool(client: Teleleo) -> None:
    copy = client.with_options(timeout=5, max_retries=0)
    assert copy._http is client._http
    assert copy.timeout == 5 and copy.max_retries == 0
    copy.close()
    assert not client._http.is_closed
