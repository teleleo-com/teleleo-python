# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [semver](https://semver.org/).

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
