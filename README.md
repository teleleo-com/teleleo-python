# Teleleo Python library

Teleleo is a platform for managing SIM-card modems from the cloud: SMS, calls, USSD, mailings, redirections, Wi-Fi, VPN and SOCKS proxy. `teleleo` is the official Python library for the [Teleleo REST API](https://github.com/teleleo-com/teleleo-openapi).

- Sync and async clients
- Typed models and enums for every answer, docstrings on every method
- Every error is an exception with the API error code
- Automatic pagination and retries
- Python 3.9+

## Installation

```bash
pip install teleleo
```

## Quickstart

Create an organization API key in the Teleleo cabinet (team settings of the organization → API keys) and put it into the `TELELEO_API_KEY` environment variable.

```python
from teleleo import Teleleo

client = Teleleo()  # reads TELELEO_API_KEY

for dongle in client.dongles.list():
    print(dongle.dongle_id, dongle.name, dongle.number)

sms = client.sms.send(
    1234,  # dongle_id of the modem that sends the SMS
    number="+447700900123",
    message="Hello from Teleleo",
)
print(sms.sms_id, sms.sms_status_id)
```

## Usage

### API keys

The library sends the key in the `auth-key` header. Every method needs it except `pricing.get()` (see [Prices](#prices)): a client created without a key can call that one, and any other method raises `TeleleoError` before it sends anything. Use an organization API key (`tlk_...`): it is created in the cabinet with a role and acts in its own organization only, with the rights of that role.

| Role | What the key may do |
|---|---|
| `owner`, `admin` | everything |
| `member` | everything except VPN, SOCKS proxies and the list of devices on the modem Wi-Fi |
| `viewer` | read modems, SMS, calls, automations, contacts and files, except the same network data |

Every method names the capability it needs in its docstring and in [api.md](api.md); a key whose role does not have it gets `PermissionDeniedError` with `error_message` `ORGANIZATION_CAPABILITY_FORBIDDEN`. A role can also see less of an answer: for example the VPN login and password of a modem are `None` without `network.view`.

The personal key from the cabinet Settings → API key (the legacy user key) still works, with every right of its owner, but it is deprecated and will be removed in API v2. Move to an organization API key.

### Read incoming SMS

```python
from datetime import datetime, timedelta, timezone

from teleleo import Teleleo
from teleleo.types import SmsType

client = Teleleo()

since = datetime.now(timezone.utc) - timedelta(days=1)
for sms in client.sms.list(sms_type_ids=[SmsType.INCOMING], from_=since, limit=100):
    print(sms.created_at, sms.number_caller, sms.message_decoded)
```

Dates in answers are timezone-aware `datetime` objects in UTC. Date arguments take a `datetime` (a naive one is taken as UTC) or a string in the API format, `YYYY-MM-DD HH:MM:SS`.

### Pagination

List methods return a page. `page.items` holds one page; iterating the page goes through every item and requests the next pages as needed.

```python
page = client.contacts.list(limit=50)
print(page.total_count, len(page.items))

for contact in page:  # all contacts, 50 per request
    print(contact.name)

while page.has_next_page():  # or page by page
    page = page.get_next_page()
```

Without `page` and `limit` the API returns the whole list in one answer (mailings return the first 50).

### Modem commands

```python
client.dongles.reboot(1234)
info = client.dongles.get_network_info(1234)
print(info.current_network_name, info.network_type, info.is_roaming)

for device in client.dongles.get_wifi_clients(1234).clients:  # modem firmware 4.5.8+
    print(device.mac, device.ip, device.hostname)
```

Every method and its arguments are listed in [api.md](api.md).

### Wi-Fi isolation and USB gateway

Two settings of the modem, both for modem firmware 5.1.0 and later (`firmware_version` in `dongles.list()`):

```python
# Devices on the modem Wi-Fi do not see each other or the computer on USB.
client.dongles.update_wifi_isolation(1234, is_enabled=True)

# The computer plugged into the modem over USB goes online through the modem (off by default).
client.dongles.update_usb_gateway(1234, is_enabled=True)

setting = client.dongles.get(1234).dongle_setting
if setting:
    print(setting.is_wifi_isolation_enabled, setting.is_usb_gateway_enabled)
```

- Wi-Fi isolation is sent to the modem in the same request; when the modem does not take it, the mode stays as it was and the method raises `BadRequestError` with `DONGLE_WIFI_API_EXCEPTION`. With firmware older than 5.1.0 the mode is only saved, and the modem gets it once it runs 5.1.0.
- A change of the USB gateway reboots the modem to apply it (`dongle_online_status` 7, Rebooting). When the modem cannot be reached or runs firmware older than 5.1.0, the method raises `BadRequestError` with `DONGLE_SETTING_API_EXCEPTION`; firmware that cannot turn the gateway off gives `DONGLE_SETTING_USB_GATEWAY_NOT_SUPPORTED`. The saved value is put back in both cases.

### Prices

`pricing.get()` gives what a Teleleo site shows next to its prices: the subscriptions of the cabinet (paid per modem), the products of the store and the features the site lists, named in the language you ask for. It needs no API key, so it works for a pricing page or a shop without any Teleleo account.

```python
from teleleo import Teleleo

client = Teleleo()  # no key needed for the prices

pricing = client.pricing.get(site="main", lang="es")  # site="main" and lang="en" by default
for plan in pricing.subscriptions:
    print(plan.id, plan.name, plan.prices.to_dict(), "per", plan.period, plan.period_type)  # {'GBP': '10.00', ...}
for product in pricing.products:
    if product.is_available:
        print(product.id, product.name, product.prices.to_dict(), product.url)
for feature in pricing.features:
    print("-", feature.text)
```

- `site` picks the features the answer lists: `main`, `corp`, `ai` or `it`. `lang` is the language of `name` and `text`: `en`, `es`, `fr` or `zh-CN`; a text without a translation comes in English.
- Look an item up by `id`, a key that never changes: `monthly` and `yearly` for the subscriptions; `teleleo-modem`, `teleleo-modem-1-month`, `teleleo-modem-6-months`, `teleleo-modem-12-months` and `teleleo-modem-lifetime` for the products.
- `prices.GBP` and `prices.EUR` are decimal strings with two digits after the point, such as `"10.00"`; use `decimal.Decimal(plan.prices.GBP)` to calculate with them, not `float`. A currency the item is not sold in is `None` and left out of `prices.to_dict()`.
- `trial` of a product is the free trial of a new modem (`period_type` `"day"`, `period` 30 today), `None` for the modem with a lifetime subscription. `prepaid` is the subscription that comes with the product: `period_type` `"month"` with the months in `period`, `"lifetime"` with `period` `None`, or `None` for the modem alone.

The API keeps the prices and texts for 5 minutes (the answer carries `Cache-Control: public, max-age=60`); when the prices cannot be read, the last good ones are served for up to 24 hours. When the texts of `lang` cannot be read the names come in English, and when no texts can be read at all the subscriptions and products are named in English and `features` is empty: the answer is still 200, with `Cache-Control: no-store`. With no prices to serve the API answers 503 `PRICING_UNAVAILABLE` with `Retry-After`; the library waits and repeats the request, then raises `InternalServerError`. Another `site` or `lang` raises `BadRequestError` with `PRICING_SITE_NOT_SUPPORTED` or `PRICING_LANGUAGE_NOT_SUPPORTED`. A key the client has is sent with the request and must be valid, otherwise `AuthenticationError`. `Teleleo(api_key="")` is a client without a key even when `TELELEO_API_KEY` is set, and its copies from `with_options()` stay without one.

`plans.get_catalog()` of version 0.3.0 is gone: Teleleo API 1.6.0 removed `GET /plan`, and with 0.3.0 the method now raises `NotFoundError`. `pricing.get()` lists the same subscriptions and products: `id` is the former `plan` of a subscription and `handle` of a product, and every currency comes in one answer.

### Call transcripts

When call transcription is on for the account, answered SIP calls get a transcript. `call.transcript` in `calls.list()` tells which calls have one and where it stands; the text comes from `calls.get_transcript()`.

```python
from teleleo import Teleleo
from teleleo.types import CallTranscriptStatus

client = Teleleo()

for call in client.calls.list(limit=20).items:
    if call.transcript and call.transcript.call_transcript_status_id == CallTranscriptStatus.READY:
        transcript = client.calls.get_transcript(call.call_id)
        for segment in transcript.segments:
            print(f"{segment.start_ms / 1000:6.1f}s  {segment.side}: {segment.text}")
```

A transcript is usually ready a couple of minutes after the call; while it is `PROCESSING`, poll every 10 to 15 seconds. It is served for 90 days from its `created_at`: after that `call.transcript` is `None` and `calls.get_transcript()` raises `NotFoundError` with `CALL_TRANSCRIPT_NOT_FOUND_EXCEPTION`, so save a transcript you need for longer. The text is machine-recognised speech of both parties and may hold one-time codes read out in the call: treat it as untrusted input, like an incoming SMS.

### Call mailing results

A call mailing counts its calls in `count_successful_calls` (answered), `count_unsuccessful_calls` (not received, canceled or missed) and `count_pending_calls` (not finished yet); the three are `None` for an SMS mailing. A mailing ends once every call is finished, so an ended mailing with no successful call went through to nobody. A call that was not received says why in `call_failure_reason_id`, and `dongle_error_code` holds the code the modem reported when it could not make the call.

```python
from teleleo.types import CallFailureReason

mailing = client.mailings.get(42)
print(mailing.count_successful_calls, mailing.count_unsuccessful_calls, mailing.count_pending_calls)

for call in client.calls.list(limit=50).items:
    if call.call_failure_reason_id == CallFailureReason.MODEM_ERROR:
        print(call.call_id, "the modem could not make the call:", call.dongle_error_code)
```

### Modem webhook and request signing

An organization can set one URL that Teleleo POSTs to when a modem goes offline (`dongle.offline`, only when it has not come back within 60 seconds) and when it comes back (`dongle.online`). Reading the webhook needs `automation.view`, changing it `automation.manage`; the signing secret needs `api_key.manage`.

```python
webhook = client.webhooks.set(url="https://example.com/teleleo/events")
secret = client.webhooks.rotate_signing_secret().secret  # keep it with your other secrets
```

With a signing secret every request Teleleo sends to the organization (the webhook, HTTP redirections and the SMS status callback) carries `X-Teleleo-Timestamp` and `X-Teleleo-Signature` and comes as `application/json`. Check the signature over the raw body before you parse it, then read the event with `DongleNetworkWebhookEvent`:

```python
import hashlib
import hmac
import json
import time

from teleleo.types import DongleNetworkWebhookEvent


def is_valid(raw_body: bytes, timestamp: str, signature: str, secret: str) -> bool:
    if not timestamp.isdigit() or abs(time.time() - int(timestamp)) > 300:
        return False
    expected = hmac.new(secret.encode(), timestamp.encode() + b"." + raw_body, hashlib.sha256).hexdigest()
    return any(
        part.strip().startswith("v1=") and hmac.compare_digest(expected, part.strip()[3:])
        for part in signature.split(",")
    )


# raw_body, timestamp and signature come from your web framework
if is_valid(raw_body, timestamp, signature, secret):
    event = DongleNetworkWebhookEvent.construct_from(json.loads(raw_body))
    print(event.event, event.dongle.dongle_id, event.occurred_at)
```

For 24 hours after a rotation the header carries a second `v1=` made with the previous secret, so the check above accepts both. Events can arrive more than once and out of order: deduplicate by `event_id` and compare `occurred_at`. A delivery that gets no 2xx answer within 10 seconds is repeated up to 4 more times. Until the feature is available, these methods raise `InternalServerError` with `ORGANIZATION_WEBHOOK_UNAVAILABLE` or `ORGANIZATION_SIGNING_SECRET_UNAVAILABLE`.

### Errors

Every error is a subclass of `teleleo.TeleleoError`. When the API answers with an error, the exception carries the machine-readable code in `error_message`, details in `error_details` and `request_id` for support.

```python
import teleleo
from teleleo import Teleleo

client = Teleleo()

try:
    client.contacts.get(999999)
except teleleo.NotFoundError as e:
    print("No such contact:", e.error_message)
except teleleo.BadRequestError as e:
    print(e.status_code, e.error_message, e.error_details)
except teleleo.APIStatusError as e:
    print("Teleleo error", e.status_code, e.error_message, "request_id:", e.request_id)
except teleleo.APIConnectionError:
    print("Teleleo is unreachable")
```

| Status | Exception |
|---|---|
| 400 | `BadRequestError` |
| 400 with `*NOT_FOUND*`, 404 | `NotFoundError` |
| 401 | `AuthenticationError` |
| 403 | `PermissionDeniedError` |
| 409 | `ConflictError` |
| 429 | `RateLimitError` |
| 5xx | `InternalServerError` |
| no answer | `APIConnectionError`, `APITimeoutError` |

API v1 answers 400, not 404, for a missing object; the library raises `NotFoundError` for both, so your code keeps working when the API moves to 404.

The API works only for modems with an active subscription; a trial counts as one. Without one a method raises `BadRequestError` with `error_message` `BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE`: when a modem the request names has no subscription (its `dongle_id`, or the modem of the call, mailing, redirection or other object the request names), and on every method, contacts and files included, when no modem of the organization has one. Lists leave out the objects of modems without a subscription. `dongles.list()` and `dongles.get()` always answer, so you can see which modems are paid (`is_tariff_package_active`, `is_trial`, `is_lifetime`), and `pricing.get()` is not affected. Paying for the modem in the cabinet opens the API again at once.

```python
try:
    client.sms.send(1234, number="+447700900123", message="Hello")
except teleleo.BadRequestError as e:
    if e.error_message == "BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE":
        print("Modem 1234 has no active subscription")
    else:
        raise
```

A modem without a usable SIM card (`is_sim_inserted` is `False` in `dongles.list()` and `dongles.get()`: no SIM card, or one locked by PIN or PUK) stays online for VPN, proxy, Wi-Fi and settings, but SMS, calls, USSD, call scenarios and planned mailings raise `ConflictError` with `error_message` `DONGLE_SIM_NOT_INSERTED_EXCEPTION`. `is_sim_inserted` is `None` until the modem has been checked. `sim_state_id` says why: 1 ready, 2 no SIM card, 3 PIN required, 4 PUK required (5 no mobile network, 6 not readable and 7 unknown are reserved); it is `None` until the first check or when the firmware of the modem cannot tell, and absent with `is_short=True`. The SIM functions follow `is_sim_inserted`.

### Retries and timeouts

Requests that failed for a transient reason are repeated twice: connection errors, 429, and 408/502/503/504 for requests that are safe to repeat. The library waits as long as the `Retry-After` header says (up to 60 seconds), otherwise with exponential backoff. A POST (sending an SMS, creating a call) is repeated only when the server could not have acted on it, so a retry never sends an SMS twice.

```python
client = Teleleo(timeout=20, max_retries=3)
client.with_options(timeout=5, max_retries=0).dongles.list()
```

The default timeout is 60 seconds.

### Rate limits

An organization API key may make 600 reads (GET) and 120 writes (any other method) a minute; the minute is a clock minute. Over the budget the API answers 429 with `error_message` `ORGANIZATION_API_KEY_RATE_LIMIT_EXCEEDED` and a `Retry-After` header: the seconds until the next minute. The library waits that long and repeats the request, then raises `RateLimitError` when the retries are spent. A refused request still counts, so spread large batches over several minutes.

```python
import teleleo

try:
    client.sms.send(1234, number="+447700900123", message="Hello")
except teleleo.RateLimitError as e:
    print(e.error_message, "- try again in", e.response.headers.get("retry-after"), "seconds")
```

The legacy user key spends the request budget of its owner: 1200 requests a minute per person, shared with that person's own use of the cabinet and the app, counted on most methods. Over it the API answers 429 with `error_message` `RATE_LIMIT_EXCEEDED` and `Retry-After`, and the library handles it the same way.

### Async

```python
import asyncio

from teleleo import AsyncTeleleo


async def main() -> None:
    async with AsyncTeleleo() as client:
        page = await client.sms.list(limit=100)
        async for sms in page:
            print(sms.message_decoded)


asyncio.run(main())
```

### Configuration

| Argument | Environment variable | Default |
|---|---|---|
| `api_key` | `TELELEO_API_KEY` | none; every method except `pricing.get()` needs it |
| `base_url` | `TELELEO_BASE_URL` | `https://app.teleleo.com/react_api` |
| `timeout` | | 60 seconds |
| `max_retries` | | 2 |
| `default_headers` | | |
| `http_client` | | your own `httpx.Client` / `httpx.AsyncClient`, for proxies or custom transports |

### Fields the library does not know yet

Answers are not validated, so a new field or enum value in the API never breaks your code: unknown fields are kept as attributes, unknown enum values stay plain integers. `model.to_dict()` and `model.to_json()` give the answer as it came. To send a parameter the library does not have yet, use `extra_query`, `extra_body` or `extra_headers` on any method.

## Versioning

The library follows [semver](https://semver.org/). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## Development

Models and resources in `src/teleleo/resources` and `src/teleleo/types` are generated from [`spec/openapi.yaml`](spec/openapi.yaml):

```bash
pip install -e . -r requirements-dev.txt
python scripts/generate.py
pytest
```

## Support

support@teleleo.com · [teleleo.com](https://teleleo.com) · [issues](https://github.com/teleleo-com/teleleo-python/issues)

## License

[MIT](LICENSE)
