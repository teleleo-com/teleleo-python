# API reference

Every method of `Teleleo` and `AsyncTeleleo`, generated from [`spec/openapi.yaml`](spec/openapi.yaml) (Teleleo API 1.10.0). `AsyncTeleleo` has the same methods; they are coroutines and return `AsyncPage` instead of `SyncPage`.

Models and enums are importable from `teleleo.types`.

Every method except `pricing.get()` needs the API key and sends it in the `auth-key` header; `pricing.get()` needs no key (the Capability column says *no key*), so a client created without a key can call it. Use an organization API key (`tlk_...`): create it in the Teleleo cabinet, in the team settings of the organization (API keys), with a role. The Capability column names what the role of the key needs for a method; a key without it gets `PermissionDeniedError` with `error_message` `ORGANIZATION_CAPABILITY_FORBIDDEN`. Roles and rate limits are described in the [README](README.md#api-keys). The legacy user key (cabinet Settings → API key) has every capability, but it is deprecated and will be removed in API v2.

The API works only for modems with an active subscription (a trial counts as one). Without one a method raises `BadRequestError` with `error_message` `BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE`, and lists leave out the objects of modems without a subscription; `dongles.list()`, `dongles.get()` and the methods that need no key are not affected. See [Errors](README.md#errors) in the README.

## `client.dongles`

Modems of the account and their commands: reboot, Wi-Fi, Wi-Fi extender, number, network info.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /dongle` | `SyncPage[DongleListItem]` | `device.view` | List modems |
| `reboot(dongle_id)` | `POST /dongle/{dongle_id}/reboot` | `bool` | `device.manage` | Reboot modem |
| `get_wifi_clients(dongle_id)` | `GET /dongle/{dongle_id}/wifi/clients` | `DongleWifiClientList` | `network.view` | List devices on modem Wi-Fi (modem firmware 4.5.8 or later) |
| `enable_wifi(dongle_id)` | `POST /dongle/{dongle_id}/wifi/enable` | `bool` | `device.manage` | Enable modem Wi-Fi |
| `disable_wifi(dongle_id)` | `POST /dongle/{dongle_id}/wifi/disable` | `bool` | `device.manage` | Disable modem Wi-Fi |
| `set_wifi_credentials(dongle_id, hotspot_name=…, hotspot_password=…)` | `POST /dongle/{dongle_id}/wifi/credentials` | `bool` | `device.manage` | Set modem Wi-Fi credentials |
| `enable_wifi_extender(dongle_id, ssid=…, password=…, wifi_extender_mode=…)` | `POST /dongle/{dongle_id}/wifi-extender/enable` | `bool` | `device.manage` | Enable Wi-Fi extender |
| `disable_wifi_extender(dongle_id)` | `POST /dongle/{dongle_id}/wifi-extender/disable` | `bool` | `device.manage` | Disable Wi-Fi extender |
| `scan_wifi_networks(dongle_id)` | `POST /dongle/{dongle_id}/wifi-extender/networks` | `bool` | `device.manage` | Scan Wi-Fi networks |
| `update_offline_notification(dongle_id, is_enabled=…)` | `PUT /dongle/{dongle_id}/setting/offline-notification` | `bool` | `device.manage` | Set offline notification |
| `update_wifi_isolation(dongle_id, is_enabled=…)` | `PUT /dongle/{dongle_id}/setting/wifi-isolation` | `bool` | `device.manage` | Set Wi-Fi isolation (modem firmware 5.1.0 or later) |
| `update_usb_gateway(dongle_id, is_enabled=…)` | `PUT /dongle/{dongle_id}/setting/usb-gateway` | `bool` | `device.manage` | Set USB gateway mode (modem firmware 5.1.0 or later) |
| `set_number(dongle_id, number=…)` | `PUT /dongle/{dongle_id}/number` | `bool` | `device.manage` | Set modem number |
| `get(dongle_id)` | `GET /dongle/{dongle_id}` | `Dongle` | `device.view` | Get modem |
| `update(dongle_id, **params)` | `PUT /dongle/{dongle_id}` | `Dongle` | `device.manage` | Update modem |
| `get_network_info(dongle_id)` | `POST /dongle/{dongle_id}/mobile-network-info` | `DongleNetworkInfo` | `device.view` | Get modem network info |
| `get_sim_identifiers(dongle_id)` | `POST /dongle/{dongle_id}/mobile-network-ids` | `DongleSimIdentifiers` | `device.view` | Get modem SIM identifiers |
| `list_statistics(dongle_id, **params)` | `GET /dongle/{dongle_id}/statistic` | `List[DongleStatistic]` | `device.view` | List modem traffic statistics |

## `client.sms`

SMS of the modems: history, sending, replies, threads.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `send(dongle_id, number=…, message=…, **params)` | `POST /dongle/{dongle_id}/outgoing-sms` | `Sms` | `sms.send` | Send SMS |
| `send_to_contact(dongle_id, contact_id=…, message=…, **params)` | `POST /dongle/{dongle_id}/outgoing-contact-sms` | `Sms` | `sms.send` | Send SMS to contact |
| `reply(dongle_id, replied_to_sms_id=…, message=…, **params)` | `POST /dongle/{dongle_id}/reply-sms` | `Sms` | `sms.send` | Reply to SMS |
| `list_threads(**params)` | `GET /sms/thread` | `SyncPage[SmsThread]` | `sms.view` | List SMS threads |
| `list(**params)` | `GET /sms` | `SyncPage[Sms]` | `sms.view` | List SMS |
| `list_for_dongle(dongle_id, **params)` | `GET /dongle/{dongle_id}/sms` | `SyncPage[Sms]` | `sms.view` | List modem SMS |
| `get(dongle_id, sms_id)` | `GET /dongle/{dongle_id}/sms/{sms_id}` | `Sms` | `sms.view` | Get SMS |
| `update(dongle_id, sms_id, **params)` | `PUT /dongle/{dongle_id}/sms/{sms_id}` | `Sms` | `sms.send` | Update SMS |
| `delete(dongle_id, sms_id)` | `DELETE /dongle/{dongle_id}/sms/{sms_id}` | `None` | `sms.send` | Delete SMS |

## `client.calls`

Calls of the modems: history, outgoing calls, transcripts.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /call` | `SyncPage[Call]` | `call.view` | List calls |
| `get_transcript(call_id)` | `GET /call/{call_id}/transcript` | `CallTranscript` | `call.view` | Get call transcript |
| `create(dongle_id, **params)` | `POST /dongle/{dongle_id}/call` | `Call` | `call.make` | Make call |
| `get(dongle_id, call_id)` | `GET /dongle/{dongle_id}/call/{call_id}` | `Call` | `call.view` | Get call |
| `delete(dongle_id, call_id)` | `DELETE /dongle/{dongle_id}/call/{call_id}` | `None` | `call.make` | Delete call |

## `client.ussd`

USSD requests through a modem.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(dongle_id, **params)` | `GET /dongle/{dongle_id}/ussd` | `SyncPage[Ussd]` | `device.manage` | List USSD requests |
| `send(dongle_id, command=…)` | `POST /dongle/{dongle_id}/ussd` | `Ussd` | `device.manage` | Send USSD |
| `get(dongle_id, ussd_id)` | `GET /dongle/{dongle_id}/ussd/{ussd_id}` | `Ussd` | `device.manage` | Get USSD request |
| `delete(dongle_id, ussd_id)` | `DELETE /dongle/{dongle_id}/ussd/{ussd_id}` | `bool` | `device.manage` | Delete USSD request |
| `delete_all(dongle_id)` | `DELETE /dongle/{dongle_id}/ussds` | `bool` | `device.manage` | Delete USSD history |

## `client.contacts`

Address book of the account.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /contact` | `SyncPage[Contact]` | `contact.view` | List contacts |
| `create(phone=…, name=…, contact_group_ids=…, **params)` | `POST /contact` | `Contact` | `contact.manage` | Create contact |
| `get(contact_id)` | `GET /contact/{contact_id}` | `Contact` | `contact.view` | Get contact |
| `update(contact_id, phone=…, name=…, contact_group_ids=…, **params)` | `PUT /contact/{contact_id}` | `Contact` | `contact.manage` | Update contact |
| `delete(contact_id)` | `DELETE /contact/{contact_id}` | `bool` | `contact.manage` | Delete contact |
| `import_contacts(data=…, **params)` | `POST /contact/import` | `ContactImportResult` | `contact.manage` | Import contacts |

## `client.contact_groups`

Groups of contacts, used by mailings, call scenarios and redirections.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /contact-group` | `SyncPage[ContactGroup]` | `contact.view` | List contact groups |
| `create(name=…, contact_ids=…)` | `POST /contact-group` | `ContactGroup` | `contact.manage` | Create contact group |
| `get(contact_group_id)` | `GET /contact-group/{contact_group_id}` | `ContactGroup` | `contact.view` | Get contact group |
| `update(contact_group_id, name=…, contact_ids=…)` | `PUT /contact-group/{contact_group_id}` | `ContactGroup` | `contact.manage` | Update contact group |
| `delete(contact_group_id)` | `DELETE /contact-group/{contact_group_id}` | `bool` | `contact.manage` | Delete contact group |

## `client.mailings`

Bulk SMS and call campaigns.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /mailing` | `SyncPage[Mailing]` | `automation.view` | List mailings |
| `create(name=…, mailing_type_id=…, mailing_entity_type_id=…, dongle_id=…, **params)` | `POST /mailing` | `Mailing` | `automation.manage` | **Deprecated.** Create mailing. Use `mailings.create_sms()` or `mailings.create_call()`. |
| `create_sms(name=…, text=…, mailing_type_id=…, dongle_id=…, **params)` | `POST /mailing/sms` | `Mailing` | `automation.manage` | Create SMS mailing |
| `create_call(name=…, mailing_type_id=…, dongle_id=…, **params)` | `POST /mailing/call` | `Mailing` | `automation.manage` | Create call mailing |
| `get(mailing_id)` | `GET /mailing/{mailing_id}` | `Mailing` | `automation.view` | Get mailing |
| `update(mailing_id, **params)` | `PUT /mailing/{mailing_id}` | `Mailing` | `automation.manage` | Update mailing |
| `delete(mailing_id)` | `DELETE /mailing/{mailing_id}` | `bool` | `automation.manage` | Delete mailing |

## `client.redirections`

Rules for incoming SMS and calls: forwarding, auto reply, HTTP callback.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /redirection` | `SyncPage[Redirection]` | `automation.view` | List redirections |
| `create(condition=…, name=…, params=…, redirection_type_id=…)` | `POST /redirection` | `Redirection` | `automation.manage` | Create redirection |
| `get(redirection_id)` | `GET /redirection/{redirection_id}` | `Redirection` | `automation.view` | Get redirection |
| `update(redirection_id, condition=…, name=…, params=…, redirection_type_id=…)` | `PUT /redirection/{redirection_id}` | `Redirection` | `automation.manage` | Update redirection |
| `delete(redirection_id)` | `DELETE /redirection/{redirection_id}` | `bool` | `automation.manage` | Delete redirection |

## `client.call_scenarios`

What a modem plays to incoming callers.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /call-scenario` | `SyncPage[CallScenario]` | `automation.view` | List call scenarios |
| `create(name=…, is_call_record=…, dongle_id=…, call_scenario_type_id=…, tmp_file_id=…, **params)` | `POST /call-scenario` | `CallScenario` | `automation.manage` | Create call scenario |
| `get(call_scenario_id)` | `GET /call-scenario/{call_scenario_id}` | `CallScenario` | `automation.view` | Get call scenario |
| `update(call_scenario_id, **params)` | `PUT /call-scenario/{call_scenario_id}` | `CallScenario` | `automation.manage` | Update call scenario |
| `delete(call_scenario_id)` | `DELETE /call-scenario/{call_scenario_id}` | `bool` | `automation.manage` | Delete call scenario |
| `retry(call_scenario_id)` | `POST /call-scenario/{call_scenario_id}/retry` | `CallScenario` | `automation.manage` | Retry call scenario delivery |

## `client.follow_up_sms_settings`

SMS a modem sends to a caller after a call.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /follow-up-sms-setting` | `SyncPage[FollowUpSmsSetting]` | `automation.view` | List follow-up SMS settings |
| `create(dongle_id=…, name=…, text=…, **params)` | `POST /follow-up-sms-setting` | `FollowUpSmsSetting` | `automation.manage` | Create follow-up SMS setting |
| `get(follow_up_sms_setting_id)` | `GET /follow-up-sms-setting/{follow_up_sms_setting_id}` | `FollowUpSmsSetting` | `automation.view` | Get follow-up SMS setting |
| `update(follow_up_sms_setting_id, dongle_id=…, name=…, text=…, **params)` | `PUT /follow-up-sms-setting/{follow_up_sms_setting_id}` | `FollowUpSmsSetting` | `automation.manage` | Update follow-up SMS setting |
| `delete(follow_up_sms_setting_id)` | `DELETE /follow-up-sms-setting/{follow_up_sms_setting_id}` | `bool` | `automation.manage` | Delete follow-up SMS setting |

## `client.public_vpn`

VPN access through a modem.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `enable(dongle_id)` | `POST /dongle/{dongle_id}/public-vpn/enable` | `bool` | `network.manage` | Enable public VPN |
| `disable(dongle_id)` | `POST /dongle/{dongle_id}/public-vpn/disable` | `bool` | `network.manage` | Disable public VPN |
| `refresh_password(dongle_id)` | `POST /dongle/{dongle_id}/public-vpn/refresh-password` | `bool` | `network.manage` | Refresh public VPN password |
| `list_sessions()` | `GET /public-vpn/connect-session-list` | `List[PublicVpnSession]` | `network.view` | List public VPN sessions |

## `client.socks_proxies`

SOCKS5 proxy through the mobile network of a modem.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /dongle-socks-proxy` | `SyncPage[DongleSocksProxy]` | `network.view` | List SOCKS proxies |
| `create(dongle_id=…, password=…, allowed_ips=…)` | `POST /dongle-socks-proxy` | `DongleSocksProxy` | `network.manage` | Create SOCKS proxy |
| `get(dongle_socks_proxy_id)` | `GET /dongle-socks-proxy/{dongle_socks_proxy_id}` | `DongleSocksProxy` | `network.view` | Get SOCKS proxy |
| `update(dongle_socks_proxy_id, password=…, allowed_ips=…)` | `PUT /dongle-socks-proxy/{dongle_socks_proxy_id}` | `DongleSocksProxy` | `network.manage` | Update SOCKS proxy |
| `delete(dongle_socks_proxy_id)` | `DELETE /dongle-socks-proxy/{dongle_socks_proxy_id}` | `bool` | `network.manage` | Delete SOCKS proxy |

## `client.sip_users`

SIP accounts of the modems.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list(**params)` | `GET /sip-user` | `List[PbxSipUser]` | `call.make` | List SIP users |
| `get(sip_user_id)` | `GET /sip-user/{sip_user_id}` | `PbxSipUser` | `call.make` | Get SIP user |

## `client.sip_accounts`

SIP accounts of an integration: people without a Teleleo account who call through chosen modems of the organization from a browser or a SIP client.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `list()` | `GET /sip-account` | `List[SipAccount]` | `call.make` | List SIP accounts |
| `create(name=…, dongle_ids=…)` | `POST /sip-account` | `SipAccount` | `call.make` | Create SIP account |
| `get(sip_account_id)` | `GET /sip-account/{sip_account_id}` | `SipAccount` | `call.make` | Get SIP account |
| `update(sip_account_id, **params)` | `PUT /sip-account/{sip_account_id}` | `SipAccount` | `call.make` | Update SIP account |
| `delete(sip_account_id)` | `DELETE /sip-account/{sip_account_id}` | `bool` | `call.make` | Delete SIP account |
| `regenerate_password(sip_account_id)` | `POST /sip-account/{sip_account_id}/password` | `SipAccount` | `call.make` | Issue a new SIP account password |

## `client.files`

Downloads, temporary audio uploads and text-to-speech.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `download(file_id)` | `GET /file/{file_id}` | `bytes` | `device.view` | Get file |
| `download_tmp(file_id)` | `GET /file/tmp/{file_id}` | `bytes` | `automation.manage` | Get temporary file |
| `upload_tmp(file_base64=…, file_name=…, **params)` | `POST /file/upload-tmp` | `TmpFile` | `automation.manage` | Upload temporary file |
| `generate_speech(text=…, voice=…, language=…)` | `POST /file/generate-speech` | `TmpFile` | `automation.manage` | Generate speech |

## `client.pricing`

Prices and texts of a Teleleo site: the subscriptions, the products and the features, in the language of the site. Public, without a key.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `get(**params)` | `GET /pricing` | `Pricing` | *no key* | Prices and texts of a Teleleo site |

## `client.webhooks`

The modem webhook of the organization and the signing secret of the requests Teleleo sends to the client.

| Method | HTTP | Returns | Capability | Description |
|---|---|---|---|---|
| `get()` | `GET /organization/webhook` | `OrganizationWebhook` | `automation.view` | Get the modem webhook |
| `set(url=…)` | `PUT /organization/webhook` | `OrganizationWebhook` | `automation.manage` | Set the modem webhook |
| `delete()` | `DELETE /organization/webhook` | `OrganizationWebhook` | `automation.manage` | Switch the modem webhook off |
| `get_signing_secret()` | `GET /organization/signing-secret` | `OrganizationSigningSecret` | `api_key.manage` | Get the signing secret |
| `rotate_signing_secret()` | `POST /organization/signing-secret` | `OrganizationSigningSecret` | `api_key.manage` | Issue or rotate the signing secret |
| `delete_signing_secret()` | `DELETE /organization/signing-secret` | `OrganizationSigningSecret` | `api_key.manage` | Switch request signing off |
