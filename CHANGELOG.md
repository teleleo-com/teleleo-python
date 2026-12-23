# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [semver](https://semver.org/).

## [0.7.0] - 2026-12-23

Supports Teleleo API 1.10.0 (99 operations).

### Added

- `sip_accounts` resource: `list()`, `create()`, `get()`, `update()`, `delete()` and `regenerate_password()` for the SIP accounts of an integration (`/sip-account`). An organization API key of type standard with `call.make` creates a SIP account for a person without a Teleleo account (`name`, `dongle_ids`); the answer carries the login, the password and `pbx_sip_connections` to register at, and the SIP login of each bound modem to dial `<pbx_sip_user>#<number>`. The legacy user key is refused. Model `SipAccount`; `PbxSipConnection` has `pbx_sip_protocol` `WSS` in it.
- `sim_state_id` 5, no mobile network, is reported now: another SIM card than the one on record that is still not on the mobile network at the second check in a row.

### Changed

- Phone numbers with formatting are normalised by the API: `+7 (993) 611-51-89` is stored as `+79936115189` in contacts, outgoing SMS, calls, call scenarios, mailings and `dongles.set_number()`. A contact whose number exists in another format is refused with `CONTACT_ERROR_IDENTIFIER_ALREADY_EXISTS_SAME_NUMBER`. See the API 1.10.0 changelog.

## [0.6.0] - 2026-12-17

Supports Teleleo API 1.8.0 and 1.9.0 (93 operations). No method is added or removed.

### Added

- `sim_state_id` on modems in `dongles.list()` (not with `is_short=True`), `dongles.get()`, `dongles.update()` and the modem of a mailing: what the modem said about its SIM card at the last check, 1 ready, 2 no SIM card, 3 PIN required, 4 PUK required (5 no mobile network, 6 not readable and 7 unknown are reserved, not reported yet). `None` until the first check or when the firmware of the modem cannot tell. Whether SMS, calls and USSD go through stays `is_sim_inserted`.

### Changed

- `pricing.get()` returns the answer instead of raising `InternalServerError` when no texts can be read at all: the subscriptions and products are named in English and `features` is empty. `InternalServerError` with `PRICING_UNAVAILABLE` now means that there are no prices to serve. The API sends `Cache-Control` with the answer (`public, max-age=60`, or `no-store` for an answer that stands in for a better one); the library does not cache.
- `public_vpn.enable()` documents `DONGLE_PUBLIC_VPN_TUNNEL_CONFLICT_EXCEPTION`: when another VPN tunnel on the server points at the address of the modem, it raises `ConflictError` with a sentence for the user in `error_details`, instead of `InternalServerError`.

### Fixed

- `pricing.get()` no longer returns a product with `prepaid` of 0 months: the modem alone has `prepaid` `None`, and a product with months of subscription is left out while the store has 0 months for it.

## [0.5.0] - 2026-12-10

Supports Teleleo API 1.7.0 (93 operations).

### Added

- `webhooks.get()`, `webhooks.set(url=...)` and `webhooks.delete()`: the modem webhook of the organization, one URL that gets `dongle.offline` and `dongle.online` of its modems (model `OrganizationWebhook`). `DongleNetworkWebhookEvent` reads the body Teleleo POSTs there. Reading needs `automation.view`, changing `automation.manage`.
- `webhooks.get_signing_secret()`, `webhooks.rotate_signing_secret()` and `webhooks.delete_signing_secret()`: the secret that signs every request Teleleo sends to the organization, the webhook, HTTP redirections and the SMS status callback (model `OrganizationSigningSecret`, capability `api_key.manage`). The [README](README.md#modem-webhook-and-request-signing) shows how to check `X-Teleleo-Signature`. Until the API has these features, the six methods raise `InternalServerError` with `ORGANIZATION_WEBHOOK_UNAVAILABLE` or `ORGANIZATION_SIGNING_SECRET_UNAVAILABLE`.
- `call_failure_reason_id` (enum `CallFailureReason`) and `dongle_error_code` on calls of a call mailing that ended as not received, in `calls.list()`, `calls.get()` and `calls.create()`: nobody answered, the modem could not make the call (with the code it reported), the modem did not confirm the call, or it sent no result within 30 minutes. Both are `None` for any other call.
- `count_successful_calls`, `count_unsuccessful_calls` and `count_pending_calls` on call mailings, `None` for an SMS mailing.
- `is_sim_inserted` on modems in `dongles.list()` (also with `is_short=True`), `dongles.get()`, `dongles.update()` and the modem of a mailing: whether the modem can use its SIM card. Without one, SMS, USSD, calls, call scenarios, planned mailings and `dongles.set_number()` raise `ConflictError` with `DONGLE_SIM_NOT_INSERTED_EXCEPTION`.

### Changed

- `files.download()` raises `NotFoundError` with `FILE_CONTENT_NOT_FOUND` when the file is known but its content is missing from the storage; it was `InternalServerError`.
- `dongles.enable_wifi_extender()` and `dongles.disable_wifi_extender()` return `True` when the command reached the modem but its answer was lost, instead of raising `BadRequestError` with `DONGLE_API_CONNECTION_EXCEPTION`, which now means the command was not sent. `is_wifi_extender_processing` stays `True` until the outcome.
- `dongles.update_wifi_isolation()` and `dongles.update_usb_gateway()` change the mode of a modem one request at a time: a request waits up to 10 seconds for another change of the same modem, then raises `BadRequestError` (`DONGLE_WIFI_API_EXCEPTION` or `DONGLE_SETTING_API_EXCEPTION`). A lost answer of the modem is checked by asking it again for up to 25 seconds.
- A transcript is served for 90 days from its `created_at`: after that `transcript` of the call is `None` in `calls.list()` and `calls.get_transcript()` raises `NotFoundError` with `CALL_TRANSCRIPT_NOT_FOUND_EXCEPTION` instead of returning it. Save a transcript you need for longer. Call recordings are not affected.
- `callback_url` of `sms.send()` and `params.url` of HTTP redirections refuse more URLs that do not lead to a public host, such as percent-encoding in the host or a host that turns into a private address once normalized.

## [0.4.0] - 2026-12-03

Supports Teleleo API 1.6.0 (87 operations).

### Added

- `pricing.get(site=..., lang=...)`: what a Teleleo site shows next to its prices, the subscriptions of the cabinet, the products of the store and the features of the site, named in English, Spanish, French or simplified Chinese (models `Pricing`, `PricingSubscription`, `PricingProduct`, `PricingPrices`, `PricingTrial`, `PricingPrepaid`, `PricingFeature`). One answer carries the prices of every currency as decimal strings, `prices.GBP` and `prices.EUR`. It needs no API key. Another `site` or `lang` raises `BadRequestError` with `PRICING_SITE_NOT_SUPPORTED` or `PRICING_LANGUAGE_NOT_SUPPORTED`; a 503 `PRICING_UNAVAILABLE` is repeated after `Retry-After`, then raises `InternalServerError`.
- The docstring of a query parameter names its default.

### Removed

- `plans.get_catalog()` and its models `PlanCatalog`, `PlanSubscription` and `PlanProduct`: Teleleo API 1.6.0 removed `GET /plan`, which now answers 404, so with 0.3.0 the method raises `NotFoundError`. Use `pricing.get()`: the same subscriptions and products with the same prices, `id` is the former `plan` of a subscription and `handle` of a product, and every currency comes in one answer. `pricing.get()` is now the one method that needs no API key.

### Deprecated

- `mailings.create()` emits `DeprecationWarning`: the API has deprecated `POST /mailing` since 1.0.0. Use `mailings.create_sms()` or `mailings.create_call()`. A method of an operation the API deprecates warns this way, and its docstring and [api.md](api.md) say what to use instead.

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
