# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [semver](https://semver.org/).

## [0.4.0] - 2026-12-03

Supports Teleleo API 1.5.0 (88 operations).

### Added

- `pricing.get(site=..., lang=...)`: what a Teleleo site shows next to its prices, the subscriptions of the cabinet, the products of the store and the features of the site, named in English, Spanish, French or simplified Chinese (models `Pricing`, `PricingSubscription`, `PricingProduct`, `PricingPrices`, `PricingTrial`, `PricingPrepaid`, `PricingFeature`). One answer carries the prices of every currency as decimal strings, `prices.GBP` and `prices.EUR`. It needs no API key. Another `site` or `lang` raises `BadRequestError` with `PRICING_SITE_NOT_SUPPORTED` or `PRICING_LANGUAGE_NOT_SUPPORTED`; a 503 `PRICING_UNAVAILABLE` is repeated after `Retry-After`, then raises `InternalServerError`.
- `plans.get_catalog()`: `prices` of every subscription and product, the price in every currency (model `PlanPrice`, `value` a float), and `trial`, the free trial of a new modem (model `PlanTrial`).
- The docstring of a query parameter names its default.

### Changed

- `plans.get_catalog()` follows the answer of API 1.4.1: `price` is `None` when the item has no price in the currency asked for, and is typed `Optional[str]`; the subscriptions and products are the same whatever `currency` is asked for; `plan` and `handle` are keys that never change, and `handle` no longer follows the address of the store page.

### Deprecated

- `plans.get_catalog()`: use `pricing.get()`, which lists the same subscriptions and products with the same prices. Every call emits `DeprecationWarning`; the API removes `GET /plan` in v2, not before 2027-03-10. Its `currency` argument and the `price` fields are deprecated as well: read `prices`.
- `PlanCatalog.currency`: the API no longer sends it (since 1.4.1), so it is always `None`. The field stays on the model, and reading it does not raise.
- `mailings.create()` emits `DeprecationWarning`: the API has deprecated `POST /mailing` since 1.0.0. Use `mailings.create_sms()` or `mailings.create_call()`.

## [0.3.0] - 2026-12-02

Supports Teleleo API 1.3.0 (87 operations).

### Added

- `plans.get_catalog(currency=...)`: the prices of Teleleo, the subscriptions of the cabinet and the products of the store, in GBP (the default) or EUR (models `PlanCatalog`, `PlanSubscription`, `PlanProduct`). Prices are decimal strings such as `"10.00"`, kept as strings. It is the one method that needs no API key.
- `dongles.update_wifi_isolation(dongle_id, is_enabled=...)` and `dongles.update_usb_gateway(dongle_id, is_enabled=...)`: Wi-Fi isolation and the USB gateway of the modem, firmware 5.1.0 and later; `is_wifi_isolation_enabled` and `is_usb_gateway_enabled` in `dongle_setting`.
- `is_lifetime` on modems in `dongles.list()` and `dongles.get()`: a lifetime subscription, which never ends and is never billed.
- `dongles.get()` and `dongles.update()` return `dongle_setting`, `public_vpn_server` and `public_vpn_endpoint`, as `dongles.list()` does.
- [api.md](api.md) names the lowest modem firmware of a method and the methods that need no key.

### Changed

- `Teleleo()` and `AsyncTeleleo()` can be created without an API key, for `plans.get_catalog()`; `client.api_key` is then `None`. Every other method raises `TeleleoError` before it sends the request, instead of the constructor raising it. `api_key=""` gives a client without a key even when `TELELEO_API_KEY` is set, and copies made with `with_options()` stay without one. A key the client has is sent with `plans.get_catalog()` as well and must be valid.
- The API works only for modems with an active subscription; a trial counts as one. A method raises `BadRequestError` with `error_message` `BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE` when a modem the request names has none, and every method does when no modem of the organization has one. Reading SMS, calls, transcripts, USSD and statistics, the reboot, the Wi-Fi hotspot, switching a function off and deleting need the subscription too, and lists leave out the objects of modems without one. `dongles.list()`, `dongles.get()` and `plans.get_catalog()` are not affected.
- For a modem without a subscription, the mailing methods raise that code instead of `MAILING_MANAGEMENT_DONGLE_TARIFF_INVALID`, and `calls.create()` and `sms.update()` raise `BadRequestError` with it instead of `NotFoundError` with `DONGLE_ERROR_DONGLE_NOT_FOUND`.
- The legacy user key is rate limited: 1200 requests a minute per person, shared with the cabinet and the app. Over it the API answers 429 `RATE_LIMIT_EXCEEDED`; the library waits for `Retry-After` and repeats the request, then raises `RateLimitError`.
- `callback_url` of `sms.send()` and `params.url` of redirections of types 4 and 5 must be an http or https URL of a public host: otherwise `BadRequestError` with `SMS_ERROR_IDENTIFIER_INVALID_CALLBACK_URL` or `PARAMS_NOT_VALID_EXCEPTION`. An e-mail address of a redirection with a control character in it is refused with `PARAMS_NOT_VALID_EXCEPTION`. Callbacks and redirections stored earlier with a private address get nothing.
- `dongles.update()` raises `REQUEST_VALIDATION_EXCEPTION` for an empty `name`, a `name` over 255 characters or a `number` over 50 (it was `DONGLE_ERROR_ERROR_WHILE_SAVING`), and `DONGLE_ERROR_CALL_SCENARIO_NOT_REMOVED` when switching `dongle_call_type_id` to 1 cannot take the call scenario off the modem. A legacy user key of an account that is not active gets `AuthenticationError` with `UNAUTHORIZED_EXCEPTION` from `dongles.get()` and `dongles.update()`, as from the other methods.

### Fixed

- `dongles.get()` and `dongles.update()` return the real `sms_outgoing`, `sms_incoming`, `call_outgoing`, `call_incoming` and `is_wifi_extender_processing`; they were always `0` and `False`.
- A modem is `dongle_online_status` 6 (Updating), and refuses SMS, USSD, mailings and the Wi-Fi client list with `ConflictError`, only while it installs a firmware update. A modem that has not fetched its new firmware yet stays Online.
- Generated docstrings no longer split paths such as `/file/generate-speech` across two lines.

## [0.2.0] - 2026-11-30

Supports Teleleo API 1.2.0 (84 operations).

### Added

- `calls.get_transcript(call_id)`: the transcript of a call, and `transcript` on calls in `calls.list()` (models `CallTranscript`, `CallTranscriptSegment`, `CallTranscriptSummary`, enum `CallTranscriptStatus`).
- `dongles.get_wifi_clients(dongle_id)`: the devices on the Wi-Fi of a modem, firmware 4.5.8 and later (models `DongleWifiClientList`, `DongleWifiClient`).
- `firmware_version` on modems in `dongles.list()`.
- Method docstrings and [api.md](api.md) name the capability the role of an organization API key needs, and the lowest modem firmware where the API sets one.

### Changed

- The docs describe the organization API key (`tlk_...`, created in the team settings of the organization with a role) as the key to use, and its roles. The legacy user key (Settings → API key) is deprecated in the API and will be removed in API v2.
- Rate limits of the organization API key (600 reads and 120 writes a minute) are documented. A 429 `ORGANIZATION_API_KEY_RATE_LIMIT_EXCEEDED` raises `RateLimitError` with that `error_message` once the automatic retries, which wait for `Retry-After`, are spent. The library behaved this way in 0.1.0 already; it is now covered by tests.

## [0.1.0] - 2026-11-10

First release: sync and async clients for the 82 operations of Teleleo API v1.0.0, typed models and enums, exceptions with API error codes, automatic pagination and retries.
