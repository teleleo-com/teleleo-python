# File generated from spec/openapi.yaml by scripts/generate.py. Do not edit by hand.

from __future__ import annotations

import datetime
from typing import Any, Dict, List, Optional

from .._models import BaseModel
from .enums import (
    CallFailureReason,
    CallScenarioApplyStatus,
    CallScenarioDeliveryError,
    CallScenarioType,
    CallStatus,
    CallTranscriptStatus,
    CallType,
    DongleOnlineErrorCode,
    DongleOnlineStatus,
    DongleSignalQuality,
    MailingEntityType,
    MailingStatus,
    MailingType,
    RedirectionType,
    SmsSourceType,
    SmsStatus,
    SmsType,
    UssdStatus,
    UssdType,
)

__all__ = [
    "Call",
    "CallScenario",
    "CallScenarioFile",
    "CallScenarioPhone",
    "CallTranscript",
    "CallTranscriptSegment",
    "CallTranscriptSummary",
    "Contact",
    "ContactGroup",
    "ContactImportError",
    "ContactImportErrorContact",
    "ContactImportResult",
    "Dongle",
    "DongleBootstrapDongle",
    "DongleDongleSetting",
    "DongleListItem",
    "DongleListItemBootstrapDongle",
    "DongleListItemDongleSetting",
    "DongleListItemPublicVpnServer",
    "DongleNetworkInfo",
    "DongleNetworkWebhookEvent",
    "DongleNetworkWebhookEventDongle",
    "DonglePublicVpnServer",
    "DongleSimIdentifiers",
    "DongleSocksProxy",
    "DongleSocksProxyServer",
    "DongleStatistic",
    "DongleWifiClient",
    "DongleWifiClientList",
    "FollowUpSmsSetting",
    "Mailing",
    "MailingHistory",
    "MailingPhone",
    "OrganizationSigningSecret",
    "OrganizationWebhook",
    "PbxSipConnection",
    "PbxSipUser",
    "Pricing",
    "PricingFeature",
    "PricingPrepaid",
    "PricingPrices",
    "PricingProduct",
    "PricingSubscription",
    "PricingTrial",
    "PublicVpnSession",
    "Redirection",
    "RedirectionCondition",
    "RedirectionParams",
    "SipAccount",
    "SipAccountDongle",
    "Sms",
    "SmsPdu",
    "SmsThread",
    "SmsThreadLastMessage",
    "TmpFile",
    "Ussd",
]


class Call(BaseModel):
    call_id: int

    dongle_id: int

    call_type_id: CallType

    number_caller: str

    number_receiver: str

    created_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    call_status_id: CallStatus

    contact: Optional[Contact] = None
    """
    The contact whose phone is the other party of the call. Returned by GET /call only, and only when there is
    such a contact (the key is absent otherwise).
    """

    duration: Optional[int]

    file_id: Optional[int]

    call_scenario_file_id: Optional[int]

    external_id: Optional[str]

    sip_call_id: Optional[str]
    """SIP Call-ID of the call."""

    mailing_history_id: Optional[int]

    scheduled_at: Optional[datetime.datetime]
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    sent_at: Optional[datetime.datetime]
    """When the call was placed; null until then. UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    call_failure_reason_id: Optional[CallFailureReason] = None

    dongle_error_code: Optional[int] = None
    """
    The error the modem reported for a call of a call mailing it could not make (`call_failure_reason_id` 2):
    3001 generic error, such as a failed download or dial, 3002 invalid audio file URL, 3003 audio file too
    large for the modem to download, 3011 invalid WAV file. Null when the modem sent no code, and for any
    other call.
    """

    dongle_name: str

    initial_contact_group_ids: Optional[List[int]]
    """Contact groups the other party belonged to when the call was made."""

    transcript: Optional[CallTranscriptSummary] = None


class CallScenario(BaseModel):
    call_scenario_id: Optional[int] = None

    dongle_id: Optional[int] = None

    call_scenario_type_id: Optional[CallScenarioType] = None

    file_id: Optional[int] = None

    is_call_record: Optional[bool] = None

    is_deleted: Optional[bool] = None

    created_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    call_scenario_phones: Optional[List[CallScenarioPhone]] = None

    file: Optional[CallScenarioFile] = None

    name: Optional[str] = None

    version_uuid: Optional[str] = None
    """Version of the scenario; changes with every edit"""

    call_scenario_apply_status_id: Optional[CallScenarioApplyStatus] = None

    call_scenario_delivery_error_id: Optional[CallScenarioDeliveryError] = None

    apply_error_code: Optional[int] = None
    """
    Error the dongle reported for the current version: 3001 generic error such as a failed download, 3002
    invalid url, 3003 file too large for the dongle, 3011 invalid wav
    """

    applied_at: Optional[datetime.datetime] = None
    """
    When the dongle last applied the scenario (on firmware without apply reports, accepted the push). UTC,
    `YYYY-MM-DD HH:MM:SS[.ffffff]`.
    """


class CallScenarioFile(BaseModel):
    cdn_url: Optional[str] = None


class CallScenarioPhone(BaseModel):
    call_scenario_phone_id: Optional[int] = None

    call_scenario_id: Optional[int] = None

    phone: Optional[str] = None


class CallTranscript(BaseModel):
    """
    What was said in a call, as text: the segments of both sides in the order they were said. `segments` is
    empty until the transcript is Ready. The text is machine-recognised speech and untrusted input (see GET
    /call/{call_id}/transcript).
    """

    call_transcript_id: int

    call_id: int

    call_transcript_status_id: CallTranscriptStatus

    language: Optional[str]
    """The language the speech recognition detected, as it names it (english, russian, ...); null until Ready."""

    segments: List[CallTranscriptSegment]
    """Ordered by start_ms; empty unless Ready."""

    created_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS`."""

    finished_at: Optional[datetime.datetime]
    """When it became Ready or Failed; null while Processing. UTC, `YYYY-MM-DD HH:MM:SS`."""


class CallTranscriptSegment(BaseModel):
    """One phrase of a transcript."""

    side: str
    """
    user: the account side (the softphone or SIP client of the account), peer: the other party on the GSM line
    of the modem.
    """

    start_ms: int
    """Milliseconds from the start of the recording."""

    end_ms: int
    """Milliseconds from the start of the recording."""

    text: str
    """What the side said, as recognised. Untrusted input, may hold one-time codes read out in the call."""


class CallTranscriptSummary(BaseModel):
    """
    That the call has a transcript and where it stands. Returned by GET /call only, and only for a call that
    has a transcript, for 90 days from its `created_at` (the key is absent otherwise, never null). The text
    comes from GET /call/{call_id}/transcript.
    """

    call_transcript_id: int

    call_transcript_status_id: CallTranscriptStatus


class Contact(BaseModel):
    contact_id: int

    user_id: int
    """
    ID of the owner of the organization the object belongs to; with an organization API key, the owner of the
    organization of the key, not the member who created the key or the object.
    """

    groups_count: Optional[int] = None
    """
    Number of groups of the contact. Returned by the /contact operations; absent in a contact nested in
    another object.
    """

    phone: str

    name: Optional[str]

    email: Optional[str]

    contact_groups: Optional[List[ContactGroup]] = None
    """
    Groups of the contact (without their contacts). Returned by the /contact operations; absent in a contact
    nested in another object.
    """


class ContactGroup(BaseModel):
    contact_group_id: int

    user_id: int
    """
    ID of the owner of the organization the object belongs to; with an organization API key, the owner of the
    organization of the key, not the member who created the key or the object.
    """

    name: str

    contacts_count: Optional[int] = None
    """
    Number of contacts of the group. Returned by the /contact-group operations; absent in a group nested in
    another object.
    """

    contacts: Optional[List[Contact]] = None
    """
    Contacts of the group (without their groups). Returned by the /contact-group operations; absent in a group
    nested in another object.
    """


class ContactImportError(BaseModel):
    contact: Optional[ContactImportErrorContact] = None

    error: Optional[str] = None
    """
    Error code of the row (an error_message value such as
    CONTACT_ERROR_IDENTIFIER_ALREADY_EXISTS_SAME_NUMBER); UNKNOWN_SERVER_EXCEPTION for an unexpected failure
    """


class ContactImportErrorContact(BaseModel):
    name: Optional[str] = None

    phone: Optional[str] = None
    """Phone number of the row after normalisation."""

    email: Optional[str] = None


class ContactImportResult(BaseModel):
    imported: Optional[int] = None
    """Number of successfully created contacts"""

    errors: Optional[List[ContactImportError]] = None
    """Rows that failed to import; main flow continues even if individual rows fail"""


class Dongle(BaseModel):
    """
    A modem. GET /dongle/{dongle_id} and PUT /dongle/{dongle_id} return every attribute plus the counters and
    bootstrap_dongle; GET /dongle returns the attributes and, in full mode, dongle_setting and
    public_vpn_server.
    """

    dongle_id: int

    bootstrap_dongle_id: int

    user_id: int
    """
    ID of the owner of the organization the object belongs to; with an organization API key, the owner of the
    organization of the key, not the member who created the key or the object.
    """

    name: str

    is_hotspot_enable: Optional[bool]

    hotspot_name: Optional[str]

    hotspot_password: Optional[str]
    """Password of the Wi-Fi hotspot of the modem; null when the role of the key has no device.manage."""

    number: Optional[str]

    is_deleted: bool

    created_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    tariff_package_id: Optional[int]

    tariff_package_end: Optional[datetime.datetime]
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    imsi: Optional[str]

    iccid: Optional[str]

    is_active: bool

    mcc: Optional[str]

    activated_at: Optional[datetime.datetime]
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    daily_sms_limit: Optional[int]

    is_tariff_package_active: bool

    is_tariff_package_enabled: bool

    dongle_signal_quality_id: Optional[DongleSignalQuality]
    """1: Bad, 2: Medium, 3: Good. Null when not set."""

    is_send_report: bool

    dongle_call_type_id: int

    is_public_vpn_enabled: bool

    public_vpn_login: Optional[str]
    """IKEv2 login for public_vpn_server; null when the role of the key has no network.view."""

    public_vpn_password: Optional[str]
    """
    IKEv2 password for public_vpn_server; POST /dongle/{dongle_id}/public-vpn/refresh-password replaces it and
    the new value is read here. Null when the role of the key has no network.view.
    """

    is_mute_incoming_call: bool

    is_trial: bool

    is_lifetime: bool
    """
    The subscription of the modem is lifetime (a modem bought in the store with one) - it never ends and is
    never billed. `is_tariff_package_active` is true; `tariff_package_id`, `tariff_package_end` and
    `trial_end` are null; `is_trial` and `is_tariff_package_enabled` are false.
    """

    trial_end: Optional[datetime.datetime]
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    dongle_online_error_code_id: Optional[DongleOnlineErrorCode]
    """
    1: Phone determination error, 2: Timeout error, 3: Unexpected error, 4: Health check failed error. Null
    when not set.
    """

    last_online_at: Optional[datetime.datetime]
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    is_sim_inserted: Optional[bool] = None
    """
    Whether the modem can use its SIM card, as of the last check. Null: not checked yet. False: no SIM card,
    or one the modem cannot use (locked by PIN or PUK); the modem works (VPN, proxy, Wi-Fi, settings,
    firmware), but SMS, calls and USSD are refused.
    """

    sim_state_id: Optional[int] = None
    """
    What the modem said about its SIM card at the last check: 1 ready, 2 no SIM card, 3 PIN required, 4 PUK
    required, 5 no mobile network (another SIM card than the one on record for the modem, still not on the
    mobile network at the second check in a row: set together with dongle_online_error_code_id 1 and a cleared
    number; a determination of the number starts once the network answers), 6 not readable (reserved), 7
    unknown (reserved). Null: not checked yet, or the firmware of the modem cannot tell. The SIM functions
    follow is_sim_inserted, not this field.
    """

    wifi_extender_ssid: Optional[str] = None
    """Network name of the Wi-Fi extender."""

    wifi_extender_password: Optional[str] = None
    """Password of the Wi-Fi extender network; null when the role of the key has no device.manage."""

    wifi_extender_mode: Optional[int] = None
    """
    Wi-Fi extender mode of the modem. Returned in the dongle nested in a mailing by the operations served by
    backend-api; GET /dongle/{dongle_id}, PUT /dongle/{dongle_id} and the operations served by backend return
    the same value as dongle_wifi_extender_mode_id.
    """

    dongle_wifi_extender_mode_id: Optional[int] = None
    """
    Wi-Fi extender mode of the modem as GET /dongle/{dongle_id} and PUT /dongle/{dongle_id} return it (the
    column name); the dongle nested in a mailing carries it as wifi_extender_mode when the operation is served
    by backend-api.
    """

    dialplan_id: Optional[int] = None
    """FreeSWITCH dialplan of the modem."""

    is_wifi_extender_processing: Optional[bool] = None
    """True while a wifi extender enable/disable command is being processed by the modem."""

    dongle_setting: Optional[DongleDongleSetting] = None
    """
    Per-modem settings the client may see. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id};
    absent - not null - when the modem has no settings, and in the dongle nested in other objects.
    """

    public_vpn_endpoint: Optional[str] = None
    """
    Use public_vpn_server.address. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id}, absent in
    the dongle nested in other objects; null when the role of the key has no network.view.
    """

    public_vpn_server: Optional[DonglePublicVpnServer] = None
    """
    VPN gateway the client connects to with public_vpn_login and public_vpn_password, the same for every
    dongle. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id}: absent - not null - in the dongle
    nested in other objects and when the role of the key has no network.view.
    """

    dongle_online_status: Optional[DongleOnlineStatus] = None

    sms_outgoing: Optional[int] = None
    """Number of outgoing SMS of the modem. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id} only."""

    sms_incoming: Optional[int] = None
    """Number of incoming SMS of the modem. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id} only."""

    call_outgoing: Optional[int] = None
    """
    Number of outgoing calls of the modem. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id}
    only.
    """

    call_incoming: Optional[int] = None
    """
    Number of incoming calls of the modem. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id}
    only.
    """

    bootstrap_dongle: Optional[DongleBootstrapDongle] = None
    """Hardware identity of the modem. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id} only."""


class DongleBootstrapDongle(BaseModel):
    """Hardware identity of the modem. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id} only."""

    imei_manufacture: Optional[str] = None
    """IMEI as manufactured."""

    pbx_sip_user: Optional[str] = None
    """SIP login of the modem on the PBX; null when the role of the key has no call.make."""


class DongleDongleSetting(BaseModel):
    """
    Per-modem settings the client may see. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id};
    absent - not null - when the modem has no settings, and in the dongle nested in other objects.
    """

    is_offline_notification_enabled: Optional[bool] = None
    """
    Email the owner when the modem goes offline. Written via PUT
    /dongle/{dongle_id}/setting/offline-notification.
    """

    is_usb_gateway_enabled: Optional[bool] = None
    """
    The modem is the gateway (default route and DNS) of the computer plugged into it over USB. Off by default.
    Takes effect from modem firmware 5.1.0 (firmware_version); older firmware is always the gateway. Written
    via PUT /dongle/{dongle_id}/setting/usb-gateway.
    """

    is_wifi_isolation_enabled: Optional[bool] = None
    """
    The saved Wi-Fi isolation mode of the modem; true means devices on its Wi-Fi do not see each other or the
    computer on USB. Applied by modem firmware 5.1.0 or newer; older firmware does not isolate, whatever the
    value. Written via PUT /dongle/{dongle_id}/setting/wifi-isolation.
    """


class DongleListItem(BaseModel):
    """
    Dongle item of GET /dongle. In short mode (is_short=true) only the required fields are returned; in full
    mode all fields (including sms/call counters, bootstrap_dongle and public_vpn_server) are present.
    """

    dongle_id: int

    bootstrap_dongle_id: Optional[int] = None

    user_id: Optional[int] = None
    """
    ID of the owner of the organization the object belongs to; with an organization API key, the owner of the
    organization of the key, not the member who created the key or the object.
    """

    name: str

    is_hotspot_enable: Optional[bool] = None

    hotspot_name: Optional[str] = None

    hotspot_password: Optional[str] = None
    """Null when the role of the key has no device.manage."""

    number: Optional[str]

    is_deleted: Optional[bool] = None

    created_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    tariff_package_id: Optional[int] = None

    tariff_package_end: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    imsi: Optional[str] = None

    iccid: Optional[str] = None

    is_active: Optional[bool] = None

    mcc: Optional[str] = None

    activated_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    daily_sms_limit: Optional[int] = None

    is_tariff_package_active: bool

    is_tariff_package_enabled: Optional[bool] = None

    dongle_signal_quality_id: Optional[DongleSignalQuality] = None
    """1: Bad, 2: Medium, 3: Good. Null when not set."""

    is_send_report: Optional[bool] = None

    dongle_call_type_id: int

    is_public_vpn_enabled: Optional[bool] = None

    public_vpn_login: Optional[str] = None
    """Null when the role of the key has no network.view."""

    public_vpn_password: Optional[str] = None
    """Null when the role of the key has no network.view."""

    is_mute_incoming_call: Optional[bool] = None

    is_trial: bool

    is_lifetime: bool
    """
    The subscription of the modem is lifetime - it never ends and is never billed (`tariff_package_end` and
    `trial_end` are null, `is_tariff_package_active` is true).
    """

    trial_end: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    dialplan_id: Optional[int] = None

    dongle_online_error_code_id: Optional[DongleOnlineErrorCode]
    """
    1: Phone determination error, 2: Timeout error, 3: Unexpected error, 4: Health check failed error. Null
    when not set.
    """

    last_online_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    is_sim_inserted: Optional[bool]
    """
    Whether the modem can use its SIM card, as of the last check. Null: not checked yet. False: no SIM card,
    or one the modem cannot use (locked by PIN or PUK); the modem works (VPN, proxy, Wi-Fi, settings,
    firmware), but SMS, calls and USSD are refused.
    """

    sim_state_id: Optional[int] = None
    """
    What the modem said about its SIM card at the last check: 1 ready, 2 no SIM card, 3 PIN required, 4 PUK
    required, 5 no mobile network (another SIM card than the one on record for the modem, still not on the
    mobile network at the second check in a row: set together with dongle_online_error_code_id 1 and a cleared
    number; a determination of the number starts once the network answers), 6 not readable (reserved), 7
    unknown (reserved). Null: not checked yet, or the firmware of the modem cannot tell. The SIM functions
    follow is_sim_inserted, not this field.
    """

    wifi_extender_ssid: Optional[str] = None

    wifi_extender_password: Optional[str] = None
    """Null when the role of the key has no device.manage."""

    dongle_wifi_extender_mode_id: Optional[int] = None

    dongle_online_status: Optional[DongleOnlineStatus]
    """
    1: Offline, 2: Online processing (connecting), 3: Error (see dongle_online_error_code_id), 4: Manual phone
    determination, 5: Online, 6: Updating, 7: Rebooting (set at once by POST /dongle/{dongle_id}/reboot, by
    PUT /dongle/{dongle_id}/setting/usb-gateway when it sends the mode to the modem, and after a connection
    that gives the modem back the USB gateway mode it lost, at most once a day). Null when not set.
    """

    is_wifi_extender_processing: bool

    sms_outgoing: Optional[int] = None

    sms_incoming: Optional[int] = None

    call_outgoing: Optional[int] = None

    call_incoming: Optional[int] = None

    firmware_version: Optional[str] = None
    """Firmware version of the modem as it last reported it; null until it reports one."""

    bootstrap_dongle: Optional[DongleListItemBootstrapDongle] = None

    public_vpn_endpoint: Optional[str] = None
    """Use public_vpn_server.address. Null when the role of the key has no network.view."""

    public_vpn_server: Optional[DongleListItemPublicVpnServer] = None
    """
    VPN gateway the client connects to with public_vpn_login and public_vpn_password. The same for every
    dongle. Absent when the role of the key has no network.view.
    """

    dongle_setting: Optional[DongleListItemDongleSetting] = None
    """Per-modem settings the client may see; absent when the modem has no settings."""


class DongleListItemBootstrapDongle(BaseModel):
    imei_manufacture: Optional[str] = None

    pbx_sip_user: Optional[str] = None
    """SIP login of the modem on the PBX; null when the role of the key has no call.make."""


class DongleListItemDongleSetting(BaseModel):
    """Per-modem settings the client may see; absent when the modem has no settings."""

    is_offline_notification_enabled: Optional[bool] = None

    is_usb_gateway_enabled: Optional[bool] = None
    """
    The modem is the gateway (default route and DNS) of the computer plugged into it over USB. Off by default.
    Takes effect from modem firmware 5.1.0 (firmware_version); older firmware is always the gateway. Written
    via PUT /dongle/{dongle_id}/setting/usb-gateway.
    """

    is_wifi_isolation_enabled: Optional[bool] = None


class DongleListItemPublicVpnServer(BaseModel):
    """
    VPN gateway the client connects to with public_vpn_login and public_vpn_password. The same for every
    dongle. Absent when the role of the key has no network.view.
    """

    type: str

    address: str

    remote_id: str
    """IKEv2 Remote ID: the identity the gateway presents."""


class DongleNetworkInfo(BaseModel):
    """Radio state reported by the modem. Signal fields that the current network type does not report are null."""

    sim_network_plmn: str

    sim_network_name: str

    current_network_plmn: str

    current_network_name: str

    is_roaming: bool

    network_type: str

    mcc: int

    mnc: int

    rsrp: Optional[int] = None

    rsrq: Optional[int] = None

    sinr: Optional[int] = None

    cid: Optional[int] = None

    ci: Optional[int] = None

    pci: Optional[int] = None

    rssi: Optional[int] = None

    tac: Optional[int] = None

    psc: Optional[int] = None

    lac: Optional[int] = None


class DongleNetworkWebhookEvent(BaseModel):
    """
    The body Teleleo POSTs to the webhook of the organization when a modem goes offline or comes back (see
    Webhooks and request signing). It is not an answer of an operation.
    """

    event_id: str
    """The id of the event, the same on every attempt; deduplicate by it."""

    event: str

    occurred_at: datetime.datetime
    """When the event happened, YYYY-MM-DD HH:MM:SS in UTC. Events can arrive out of order; compare this."""

    dongle: DongleNetworkWebhookEventDongle

    dongle_online_status: DongleOnlineStatus

    offline_since: str
    """
    The last heartbeat of the modem before it went offline, YYYY-MM-DD HH:MM:SS in UTC; dongle.online carries
    the value of its dongle.offline.
    """


class DongleNetworkWebhookEventDongle(BaseModel):
    dongle_id: int

    name: Optional[str]

    number: Optional[str]


class DonglePublicVpnServer(BaseModel):
    """
    VPN gateway the client connects to with public_vpn_login and public_vpn_password, the same for every
    dongle. Returned by GET /dongle/{dongle_id} and PUT /dongle/{dongle_id}: absent - not null - in the dongle
    nested in other objects and when the role of the key has no network.view.
    """

    type: str

    address: str

    remote_id: str
    """IKEv2 Remote ID: the identity the gateway presents."""


class DongleSimIdentifiers(BaseModel):
    """Identifiers of the SIM card and the modem."""

    iccid: str

    imsi: str

    imei: str

    number: str
    """Phone number as the modem reports it; may be empty."""


class DongleSocksProxy(BaseModel):
    dongle_socks_proxy_id: int

    dongle_id: int

    login: str

    password: str

    allowed_ips: List[str]

    server: DongleSocksProxyServer
    """The SOCKS5 gateway the client connects to with login and password; the same for every proxy."""

    is_active: bool
    """
    The proxy accepts connections: true while the modem has an active subscription or trial. The credentials
    stay when it becomes false and work again once the subscription is active.
    """

    created_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""


class DongleSocksProxyServer(BaseModel):
    """The SOCKS5 gateway the client connects to with login and password; the same for every proxy."""

    address: str

    port: int


class DongleStatistic(BaseModel):
    dongle_statistic_id: Optional[int] = None

    dongle_id: Optional[int] = None

    read: Optional[int] = None
    """Bytes received by the modem in the sample."""

    write: Optional[int] = None
    """Bytes sent by the modem in the sample."""

    time: Optional[datetime.datetime] = None
    """Moment of the sample, UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""


class DongleWifiClient(BaseModel):
    mac: str

    ip: Optional[str]
    """IPv4 or IPv6, as the modem reports it; null when it does not know one."""

    hostname: Optional[str]
    """The name the device sent in DHCP; null when it sent none."""

    connected_time: Optional[int]
    """Seconds the device had been connected when the modem was asked."""


class DongleWifiClientList(BaseModel):
    clients: List[DongleWifiClient]

    count: int

    updated_at: datetime.datetime
    """When the modem answered. UTC, `YYYY-MM-DD HH:MM:SS`."""


class FollowUpSmsSetting(BaseModel):
    follow_up_sms_setting_id: int

    dongle_id: int

    name: str

    text: str

    ringing_duration_timeout: Optional[int] = None

    call_duration_timeout: Optional[int] = None

    daily_sms_limit: Optional[int] = None


class Mailing(BaseModel):
    mailing_id: Optional[int] = None

    dongle_id: Optional[int] = None

    count_mailing_phones: Optional[int] = None

    count_successful_calls: Optional[int] = None
    """
    Calls of a call mailing that were answered (`call_status_id` 4). A mailing ends once every call is
    finished, answered or not, so an ended mailing with no successful call went through to nobody. Counts the
    calls made when the mailing was sent, one per recipient at that moment, so the three counts need not add
    up to `count_mailing_phones`; all three are 0 until the mailing is sent, and null for an SMS mailing.
    """

    count_unsuccessful_calls: Optional[int] = None
    """
    Calls of a call mailing that ended without an answer: not received (5; `call_failure_reason_id` of the
    call says why), canceled (6) or missed (7). Null for an SMS mailing.
    """

    count_pending_calls: Optional[int] = None
    """
    Calls of a call mailing that are not finished yet: created (1), enqueued (2) or sent to the modem (3).
    Null for an SMS mailing.
    """

    mailing_type_id: Optional[MailingType] = None

    mailing_status_id: Optional[MailingStatus] = None

    mailing_entity_type_id: Optional[MailingEntityType] = None

    mailing_history: Optional[MailingHistory] = None
    """The last run of the mailing; null while it has not run."""

    name: Optional[str] = None

    is_deleted: Optional[bool] = None

    scheduled_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    created_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    text: Optional[str] = None

    file_id: Optional[int] = None

    is_call_record: Optional[bool] = None

    user_id: Optional[int] = None
    """
    ID of the owner of the organization the object belongs to; with an organization API key, the owner of the
    organization of the key, not the member who created the key or the object.
    """

    contacts: Optional[List[Contact]] = None

    contact_groups: Optional[List[ContactGroup]] = None

    mailing_phones: Optional[List[MailingPhone]] = None

    dongle: Optional[Dongle] = None


class MailingHistory(BaseModel):
    mailing_history_id: Optional[int] = None

    mailing_id: Optional[int] = None

    created_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""


class MailingPhone(BaseModel):
    mailing_phone_id: Optional[int] = None

    mailing_id: Optional[int] = None

    phone: Optional[str] = None


class OrganizationSigningSecret(BaseModel):
    """The secret the requests of the organization are signed with (see Webhooks and request signing)."""

    is_enabled: bool
    """The organization has a secret and its requests are signed."""

    secret: Optional[str] = None
    """
    The current secret, whsec_ followed by base64url; the HMAC key is this whole string. null when signing is
    off.
    """

    created_at: Optional[datetime.datetime] = None
    """When the current secret was issued."""

    previous_secret_expires_at: Optional[datetime.datetime] = None
    """
    Until when the requests also carry a signature made with the previous secret, after a rotation; null
    without a previous secret.
    """


class OrganizationWebhook(BaseModel):
    """The modem webhook of the organization (see Webhooks and request signing)."""

    is_enabled: bool

    url: Optional[str] = None
    """
    The URL events are POSTed to; null when the webhook is off and when the role of the key has no
    automation.manage.
    """

    created_at: Optional[datetime.datetime] = None

    updated_at: Optional[datetime.datetime] = None


class PbxSipConnection(BaseModel):
    """
    Where a SIP account registers. pbx_sip_url is the host of the PBX and the SIP domain; pbx_sip_protocol is
    UDP/TCP or TLS for a SIP client, and WSS (a WebSocket over TLS, for a browser) for the SIP accounts of an
    integration only.
    """

    pbx_sip_url: Optional[str] = None

    pbx_sip_port: Optional[int] = None

    pbx_sip_protocol: Optional[str] = None


class PbxSipUser(BaseModel):
    pbx_sip_user_id: int

    user_id: int
    """
    ID of the owner of the organization the object belongs to; with an organization API key, the owner of the
    organization of the key, not the member who created the key or the object.
    """

    sip_login: str

    sip_password: str

    dialplan_id: Optional[int] = None

    dongle_id: Optional[int] = None
    """The modem of the SIP account; always set."""

    pbx_sip_connections: List[PbxSipConnection]


class Pricing(BaseModel):
    """The prices and texts of a Teleleo site (see GET /pricing)."""

    subscriptions: List[PricingSubscription]
    """
    The subscriptions of the cabinet, one per id, in the order Teleleo shows them; monthly before yearly
    unless that order says otherwise.
    """

    products: List[PricingProduct]
    """
    The products of the store, one per id: the ones without months of subscription (prepaid null or lifetime)
    first, then by the months of prepaid ascending, then by the name in English. A product of the store
    without one of the ids is not listed, nor is one with months of subscription (teleleo-modem-1-month,
    teleleo-modem-6-months, teleleo-modem-12-months) that has 0 months in the store.
    """

    features: List[PricingFeature]
    """
    What the site lists as the features of Teleleo, in the order to show them; empty for a site that lists
    none, and when no texts can be read (see GET /pricing).
    """


class PricingFeature(BaseModel):
    """A feature a Teleleo site lists."""

    id: str
    """The key of the feature, which never changes."""

    text: str
    """The feature in lang, in English without a translation."""


class PricingPrepaid(BaseModel):
    """The subscription paid with a product."""

    period_type: str
    """The unit of period; lifetime for a subscription that never ends."""

    period: Optional[int]
    """The months of subscription; null for a lifetime subscription."""


class PricingPrices(BaseModel):
    """
    The price in every currency the item is sold in, by currency code: a decimal string with two digits after
    the point. A currency the item is not sold in, or whose prices cannot be read now, is left out, never
    null.
    """

    GBP: Optional[str] = None
    """The price in pounds sterling."""

    EUR: Optional[str] = None
    """The price in euros."""


class PricingProduct(BaseModel):
    """A product of the Teleleo store."""

    id: str
    """
    The key of the product, which never changes: look the product up by it. One of teleleo-modem (the modem
    alone), teleleo-modem-lifetime (the modem with a lifetime subscription), teleleo-modem-1-month,
    teleleo-modem-6-months and teleleo-modem-12-months (the modem with 1, 6 or 12 months of subscription); a
    new product gets a new key.
    """

    name: str
    """The name of the product in the store, in lang; in English without a translation."""

    prices: PricingPrices

    trial: Optional[PricingTrial]
    """
    The free trial the modem gets, counted from its first activation; the months of subscription that come
    with the product start after it. Null for the modem with a lifetime subscription, which never pays one.
    """

    prepaid: Optional[PricingPrepaid]
    """
    The subscription that comes with the product: months (period_type month, period the months) or a lifetime
    subscription (period_type lifetime, period null); null for the modem alone.
    """

    url: str
    """The page of the product in the store. It follows the store, so it may change; id does not."""

    is_available: bool
    """Whether the store sells the product now."""


class PricingSubscription(BaseModel):
    """A subscription of the cabinet; a subscription is paid per modem."""

    id: str
    """The plan: the key of the subscription, which never changes."""

    name: str
    """The name of the plan in lang, in English without a translation."""

    period_type: str
    """The unit of the billing period."""

    period: int
    """The length of the billing period, in period_type."""

    prices: PricingPrices


class PricingTrial(BaseModel):
    """A free trial."""

    period_type: str
    """The unit of period."""

    period: int
    """The length of the trial, in period_type."""


class PublicVpnSession(BaseModel):
    ip: str
    """Client address inside the VPN."""

    name: str
    """Name of the modem."""

    username: str
    """VPN login the session was opened with (public_vpn_login of the modem)."""

    dongle_id: int


class Redirection(BaseModel):
    redirection_id: Optional[int] = None

    user_id: Optional[int] = None
    """
    ID of the owner of the organization the object belongs to; with an organization API key, the owner of the
    organization of the key, not the member who created the key or the object.
    """

    redirection_type_id: Optional[RedirectionType] = None

    name: Optional[str] = None

    created_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    condition: Optional[RedirectionCondition] = None

    params: Optional[RedirectionParams] = None


class RedirectionCondition(BaseModel):
    """
    When the redirection fires: one rule, checked against every incoming SMS (redirection types 1, 3, 4, 5) or
    incoming call (type 2) of the account.

    A rule is a JSON array. A comparison is `[operator, field, value]`; `["and", rule, rule, ...]` and `["or",
    rule, rule, ...]` combine rules. The top level is a single rule, usually `and`.

    Fields are the attributes of the event, prefixed by the object: `sms_<field>` (the SMS schema:
    `sms_number_caller`, `sms_contact_id`, `sms_initial_contact_group_ids`, `sms_sms_source_type_id`,
    `sms_message_decoded`, ...), `call_<field>` (the call: `call_number_caller`, `call_contact_id`,
    `call_initial_contact_group_ids`, ...), `dongle_<field>` (the modem that received it: `dongle_dongle_id`,
    `dongle_name`, ...) and `contact_<field>` (the contact of the sender, when there is one). A field the
    event does not have compares as null.

    Operators: `=`, `!=`, `<`, `>` (one value); `in`, `!in` (a list of values); `regexp`, `!regexp` (a PCRE
    with delimiters, for example `/^bank$/ui`); `like`, `!like` (case-insensitive substring);
    `intersect_source`, `!intersect_source` (a list field such as `sms_initial_contact_group_ids` shares a
    value with the list); `is_empty`, `!is_empty` (`[operator, field]`, no value).

    Checked on save (400 CONDITION_NOT_VALID_EXCEPTION unless said otherwise):
    - the rule must parse: not empty, a known operator, the right number and types of arguments;
    - `["in", "dongle_dongle_id", [ids]]` as a direct child of the top-level `and` limits the redirection to
    these modems (GET /redirection filters by it too); every id must be a modem of the account with an active
    tariff (400 DONGLE_NOT_FOUND for an unknown id or an id of another account, a tariff error otherwise).
    Without it the redirection applies to every modem;
    - a `regexp` inside an `or` that is a direct child of the top-level rule may only test `sms_number_caller`
    or `call_number_caller` and must be `/^<letters or digits>$/ui` (an alphanumeric sender name);
    - for an auto reply (type 3), every number of a `sms_number_caller` list that is a direct child of the
    top-level rule is a valid phone number in `+<digits>` form.
    """

    pass


class RedirectionParams(BaseModel):
    """
    What the redirection does. Required keys depend on redirection_type_id (400 PARAMS_NOT_VALID_EXCEPTION
    otherwise):
    - 1 (SMS) and 2 (call): at least one delivery target - a non-empty `email`, or at least one item in
    `emails` or `telegram_chat_ids`;
    - 3 (auto reply): `auto_reply_message`;
    - 4 (silent) and 5 (HTTP): `url`, an absolute URL.

    Other keys are stored as sent and returned as is.
    """

    email: Optional[str] = None
    """
    One e-mail address to deliver to (types 1 and 2); an address with a control character, such as a line
    break, is refused.
    """

    emails: Optional[List[str]] = None
    """E-mail addresses to deliver to (types 1 and 2); each must be a valid address."""

    telegram_chat_ids: Optional[List[str]] = None
    """
    Telegram chat ids to deliver to (types 1 and 2); digits with an optional leading minus, as a string or a
    number.
    """

    auto_reply_message: Optional[str] = None
    """Text of the reply SMS (type 3, required)."""

    forwarding_message: Optional[str] = None
    """Optional text stored with the redirection."""

    url: Optional[str] = None
    """
    URL that receives the event (types 4 and 5, required); an http or https URL of a public host, so an
    address of a private network, a single-label or internal name and any other scheme are refused.
    """


class SipAccount(BaseModel):
    """A SIP account of an integration, as the key that created it sees it (see SIP accounts of an integration)."""

    sip_account_id: int

    name: str

    sip_login: str
    """The SIP user name - the user part of the address and the authorization name."""

    sip_password: str
    """The SIP password, 32 characters (letters, digits, - and _)."""

    dongles: List[SipAccountDongle]
    """
    The modems bound to the account, in the order they were bound. A modem deleted, moved to another
    organization or without a SIP login is not listed.
    """

    pbx_sip_connections: List[PbxSipConnection]
    """
    Where to register - the servers of GET /sip-user (UDP/TCP and TLS) and the WebSocket address for a browser
    (WSS).
    """

    created_at: datetime.datetime
    """YYYY-MM-DD HH:MM:SS in UTC."""

    updated_at: datetime.datetime
    """YYYY-MM-DD HH:MM:SS in UTC; changes with the name, the modems and the password."""


class SipAccountDongle(BaseModel):
    dongle_id: int

    pbx_sip_user: str
    """
    The SIP login of the modem on the PBX, the bootstrap_dongle.pbx_sip_user of GET /dongle/{dongle_id}; dial
    <pbx_sip_user>#<number> to call through this modem.
    """


class Sms(BaseModel):
    sms_id: int

    dongle_id: int

    sms_type_id: SmsType

    sms_status_id: SmsStatus

    network_status_code: Optional[int]
    """
    Status code from the delivery report of an outgoing SMS: 0 delivered to the handset (sms_status_id 2), 32
    to 63 the network is still trying (stays 1), any other code not delivered (3); null while no delivery
    report came: the acknowledgement the modem sends right after taking the SMS carries no code and leaves
    sms_status_id as it is.
    """

    sms_source_type_id: Optional[SmsSourceType]
    """1: Local, 2: International, 3: Short (short code or alphanumeric sender). Null when not set."""

    number_caller: str

    pdus: Optional[List[SmsPdu]]
    """
    Raw PDUs of the message as the modem received them, one item per part of a multipart SMS; null when the
    SMS was not received as PDUs.
    """

    initial_contact_group_ids: Optional[List[int]]
    """Contact groups the sender belonged to when the SMS was received."""

    number_receiver: str

    sms_center: Optional[str]

    sms_source_country_code: Optional[str]

    message_decoded: str

    callback_url: Optional[str]

    created_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    scheduled_at: Optional[datetime.datetime]
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    external_id: Optional[str]

    dongle_name: Optional[str] = None
    """Name of the modem. Returned by GET /sms and GET /dongle/{dongle_id}/sms only."""

    replied_to_sms_id: Optional[int]

    mailing_history_id: Optional[int]
    """The mailing run that sent this SMS; null for an SMS outside a mailing."""

    contact: Optional[Contact] = None
    """
    The contact whose phone is the other party of the SMS. Returned by GET /sms and GET
    /dongle/{dongle_id}/sms only, and only when there is such a contact (the key is absent otherwise).
    """

    replied_from_sms: Optional[Sms] = None
    """
    The reply sent to this SMS (the SMS whose replied_to_sms_id is this sms_id), null when there is none;
    without its own redirections, replied_from_sms, contact and dongle_name. Returned by GET /sms, GET
    /dongle/{dongle_id}/sms, GET /dongle/{dongle_id}/sms/{sms_id} and PUT /dongle/{dongle_id}/sms/{sms_id};
    absent in the answers of the sending operations.
    """

    redirections: Optional[List[Redirection]] = None
    """
    Redirection rules that fired on this SMS. Returned by GET /sms, GET /dongle/{dongle_id}/sms, GET
    /dongle/{dongle_id}/sms/{sms_id} and PUT /dongle/{dongle_id}/sms/{sms_id}; absent in the answers of the
    sending operations.
    """


class SmsPdu(BaseModel):
    pdu: str
    """PDU in hex."""

    length: Optional[int] = None
    """Present on SMS received before 2024-04."""

    time: Optional[int] = None
    """Unix time; present on SMS received before 2024-04."""


class SmsThread(BaseModel):
    dongle_id: int

    contact_number: str

    last_message: SmsThreadLastMessage


class SmsThreadLastMessage(BaseModel):
    sms_id: int

    preview: str

    created_at: datetime.datetime
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    is_incoming: bool

    sms_status_id: int


class TmpFile(BaseModel):
    tmp_file_id: str
    """
    Temporary file id: `<2 hex>/<32 hex>/<file name>` (three segments with slashes). Read it with GET
    /file/tmp/{file_id}, attach it through tmp_file_id of a call scenario or a call mailing.
    """


class Ussd(BaseModel):
    ussd_id: Optional[int] = None

    dongle_id: Optional[int] = None

    ussd_status_id: Optional[UssdStatus] = None

    ussd_type_id: Optional[UssdType] = None

    command: Optional[str] = None

    response: Optional[str] = None

    external_id: Optional[str] = None

    raw_webhook_data: Optional[Dict[str, Any]] = None

    created_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""

    updated_at: Optional[datetime.datetime] = None
    """UTC, `YYYY-MM-DD HH:MM:SS[.ffffff]`."""


for _model in (
    Call,
    CallScenario,
    CallScenarioFile,
    CallScenarioPhone,
    CallTranscript,
    CallTranscriptSegment,
    CallTranscriptSummary,
    Contact,
    ContactGroup,
    ContactImportError,
    ContactImportErrorContact,
    ContactImportResult,
    Dongle,
    DongleBootstrapDongle,
    DongleDongleSetting,
    DongleListItem,
    DongleListItemBootstrapDongle,
    DongleListItemDongleSetting,
    DongleListItemPublicVpnServer,
    DongleNetworkInfo,
    DongleNetworkWebhookEvent,
    DongleNetworkWebhookEventDongle,
    DonglePublicVpnServer,
    DongleSimIdentifiers,
    DongleSocksProxy,
    DongleSocksProxyServer,
    DongleStatistic,
    DongleWifiClient,
    DongleWifiClientList,
    FollowUpSmsSetting,
    Mailing,
    MailingHistory,
    MailingPhone,
    OrganizationSigningSecret,
    OrganizationWebhook,
    PbxSipConnection,
    PbxSipUser,
    Pricing,
    PricingFeature,
    PricingPrepaid,
    PricingPrices,
    PricingProduct,
    PricingSubscription,
    PricingTrial,
    PublicVpnSession,
    Redirection,
    RedirectionCondition,
    RedirectionParams,
    SipAccount,
    SipAccountDongle,
    Sms,
    SmsPdu,
    SmsThread,
    SmsThreadLastMessage,
    TmpFile,
    Ussd,
):
    _model.model_rebuild()
