# File generated from spec/openapi.yaml by scripts/generate.py. Do not edit by hand.

from __future__ import annotations

import datetime
from typing import Iterable, List, Optional, Union, cast

from typing_extensions import Literal

from .._models import construct_type
from .._pagination import AsyncPage, SyncPage
from .._resource import AsyncAPIResource, SyncAPIResource
from .._types import NOT_GIVEN, Body, Headers, NotGiven, Query, Timeout
from .._utils import path_param
from ..types import (
    Dongle,
    DongleListItem,
    DongleNetworkInfo,
    DongleSimIdentifiers,
    DongleStatistic,
    DongleWifiClientList,
)

__all__ = ["DonglesResource", "AsyncDonglesResource"]


class DonglesResource(SyncAPIResource):
    """Modems of the account and their commands: reboot, Wi-Fi, Wi-Fi extender, number, network info."""

    def list(
        self,
        *,
        page: Union[int, NotGiven] = NOT_GIVEN,
        limit: Union[int, NotGiven] = NOT_GIVEN,
        dongle_ids: Union[Iterable[int], NotGiven] = NOT_GIVEN,
        order_by: Union[str, NotGiven] = NOT_GIVEN,
        order: Union[Literal["asc", "desc"], NotGiven] = NOT_GIVEN,
        is_active: Union[bool, NotGiven] = NOT_GIVEN,
        is_short: Union[bool, NotGiven] = NOT_GIVEN,
        is_tariff_package_active: Union[bool, NotGiven] = NOT_GIVEN,
        is_tariff_package_enabled: Union[bool, NotGiven] = NOT_GIVEN,
        dongle_call_type_ids: Union[Iterable[int], NotGiven] = NOT_GIVEN,
        name: Union[str, NotGiven] = NOT_GIVEN,
        number: Union[str, NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> SyncPage[DongleListItem]:
        """
        List modems.

        Modems of the account. In full mode every field of the Dongle schema that the list serves is returned;
        dongle_setting and public_vpn_server are present in full mode only. The cheapest call is GET
        /dongle?is_short=1&limit=1: use it to check that an API key works. Newest first by default (created_at
        descending, then the id descending).

        Args:
          page: Page number, 0-based.
          limit: Number of items per page, 1 to 1000.
          dongle_ids: Array of integers representing dongle IDs
          order_by: Attribute to sort by, sent together with order. One of: dongleId, name, number, createdAt,
                updatedAt, activatedAt, lastOnlineAt, isActive, isTariffPackageActive, tariffPackageEnd,
                recentOutgoingSmsCount, recentOutgoingCallCount.
          order: Sort direction, sent together with order_by. Without order_by and order the list is newest first:
                created_at descending, then the id descending.
          is_active: Filter by dongle active flag
          is_short: Short mode: only dongle_id, name, number, is_trial, is_tariff_package_active, is_lifetime,
                dongle_online_status, dongle_online_error_code_id, dongle_call_type_id,
                is_wifi_extender_processing and is_sim_inserted per modem; the cheapest call, also fit to
                check that the key works.
          is_tariff_package_active: Filter by an active subscription.
          is_tariff_package_enabled: Filter by an enabled subscription.
          dongle_call_type_ids: Filter by how incoming calls are handled: 1 - SIP, 2 - call scenario
          name: Filter by a fragment of the name, case-insensitive.
          number: Filter by a fragment of the phone number.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION.

        Capability the role of an organization API key needs: ``device.view``.
        """
        return self._client._get_page(
            "/dongle",
            query={
                "page": page,
                "limit": limit,
                "dongle_ids[]": dongle_ids,
                "order_by": order_by,
                "order": order,
                "is_active": is_active,
                "is_short": is_short,
                "is_tariff_package_active": is_tariff_package_active,
                "is_tariff_package_enabled": is_tariff_package_enabled,
                "dongle_call_type_ids[]": dongle_call_type_ids,
                "name": name,
                "number": number,
            },
            item_key="dongles",
            item_type=DongleListItem,
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )

    def reboot(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Reboot modem.

        200 means the reboot is accepted, not done: dongle_online_status becomes 7 (REBOOTING) at once and
        goes back to an online or offline status when the modem returns. A repeated call while a reboot is in
        progress (about 180 s for the API stage, then the SMS stage) is a no-op that also answers 200. The
        reboot is accepted regardless of the online state (the subscription is needed, see Subscription);
        track progress through dongle_online_status in GET /dongle or GET /dongle/{dongle_id}.

        Args:
          dongle_id: Identifier in the path

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/reboot",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def get_wifi_clients(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> DongleWifiClientList:
        """
        List devices on modem Wi-Fi.

        Devices connected to the Wi-Fi hotspot of the modem. The modem is asked only when this is called; its
        answer, a failure included, is kept for 20 seconds: a call within that time gets it without asking the
        modem again, and updated_at tells when the modem answered. Turning Wi-Fi on or off and new Wi-Fi
        credentials drop the kept answer. The computer on USB is not in the list. Available from modem
        firmware 4.5.8; older firmware answers 409 DONGLE_WIFI_CLIENT_LIST_NOT_SUPPORTED_EXCEPTION.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_CLIENT_LIST_DONGLE_OFFLINE_EXCEPTION, DONGLE_WIFI_CLIENT_LIST_DONGLE_BUSY_EXCEPTION,
        DONGLE_WIFI_CLIENT_LIST_NOT_SUPPORTED_EXCEPTION, DONGLE_WIFI_CLIENT_LIST_DONGLE_UNAVAILABLE_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``network.view``.

        Needs modem firmware 4.5.8 or later.
        """
        data = self._client._request(
            "GET",
            f"/dongle/{path_param(dongle_id)}/wifi/clients",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(DongleWifiClientList, construct_type(DongleWifiClientList, data))

    def enable_wifi(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Enable modem Wi-Fi.

        Turns the Wi-Fi hotspot of the modem on; the modem must be online. Answers {"status": true} when the
        command is accepted; is_hotspot_enable in GET /dongle/{dongle_id} follows once the modem applied it.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_ALREADY_IN_THE_SAME_STATUS_EXCEPTION, DONGLE_API_CONNECTION_EXCEPTION,
        DONGLE_API_HTTP_RESPONSE_EXCEPTION, BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi/enable",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def disable_wifi(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Disable modem Wi-Fi.

        Turns the Wi-Fi hotspot of the modem off; the modem must be online. Answers {"status": true} when the
        command is accepted.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_ALREADY_IN_THE_SAME_STATUS_EXCEPTION, DONGLE_API_CONNECTION_EXCEPTION,
        DONGLE_API_HTTP_RESPONSE_EXCEPTION, BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi/disable",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def set_wifi_credentials(
        self,
        dongle_id: int,
        *,
        hotspot_name: str,
        hotspot_password: str,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set modem Wi-Fi credentials.

        Sets the name and the password of the Wi-Fi hotspot of the modem.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_INVALID_SSID_EXCEPTION, DONGLE_WIFI_INVALID_PASSWORD_EXCEPTION, DONGLE_WIFI_API_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi/credentials",
            body={"hotspot_name": hotspot_name, "hotspot_password": hotspot_password},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def enable_wifi_extender(
        self,
        dongle_id: int,
        *,
        ssid: str,
        password: str,
        wifi_extender_mode: int,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Enable Wi-Fi extender.

        Connects the modem to an external Wi-Fi network as a client (extender mode); the modem must be online.
        is_wifi_extender_processing is true in GET /dongle while the modem applies the command. A 200 response
        means the modem accepted the command, not that it has been applied, because the modem switches its
        network after answering, so the result arrives asynchronously as the push event
        dongle_wifi_extender_processing_success or dongle_wifi_extender_processing_error. If the command was
        written to the modem but the modem did not answer in time, the response is still 200 and the outcome
        is reported the same way, by the modem's status webhook or, if none arrives, within about 3 minutes
        from the modem state saved on the server. If the command could not be sent at all, the response is 400
        DONGLE_API_CONNECTION_EXCEPTION.

        Args:
          dongle_id: ID of the dongle
          wifi_extender_mode: 2=ENABLED, 3=ENABLED_COMBINED

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_WIFI_EXTENDER_LOCKED_EXCEPTION,
        DONGLE_API_CONNECTION_EXCEPTION, DONGLE_API_HTTP_RESPONSE_EXCEPTION.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi-extender/enable",
            body={"ssid": ssid, "password": password, "wifi_extender_mode": wifi_extender_mode},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def disable_wifi_extender(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Disable Wi-Fi extender.

        Disconnects the modem from the external Wi-Fi network; the modem must be online.
        is_wifi_extender_processing is true in GET /dongle while the modem applies the command. A 200 response
        means the modem accepted the command, not that it has been applied, because the modem switches its
        network after answering, so the result arrives asynchronously as the push event
        dongle_wifi_extender_processing_success or dongle_wifi_extender_processing_error. If the command was
        written to the modem but the modem did not answer in time, the response is still 200 and the outcome
        is reported the same way, by the modem's status webhook or, if none arrives, within about 3 minutes
        from the modem state saved on the server. If the command could not be sent at all, the response is 400
        DONGLE_API_CONNECTION_EXCEPTION.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_EXTENDER_LOCKED_EXCEPTION, DONGLE_API_CONNECTION_EXCEPTION,
        DONGLE_API_HTTP_RESPONSE_EXCEPTION, BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi-extender/disable",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def scan_wifi_networks(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Scan Wi-Fi networks.

        Asks the modem to scan the Wi-Fi networks around it; the modem must be online.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_API_CONNECTION_EXCEPTION,
        DONGLE_API_HTTP_RESPONSE_EXCEPTION.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi-extender/networks",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def update_offline_notification(
        self,
        dongle_id: int,
        *,
        is_enabled: bool,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set offline notification.

        Turns the e-mail to the owner about the modem going offline on or off; shown as
        dongle_setting.is_offline_notification_enabled in GET /dongle.

        Args:
          dongle_id: ID of the dongle
          is_enabled: Enable (true) or disable (false) email when the modem goes offline

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_SETTING_NOT_FOUND, BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}/setting/offline-notification",
            body={"is_enabled": is_enabled},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def update_wifi_isolation(
        self,
        dongle_id: int,
        *,
        is_enabled: bool,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set Wi-Fi isolation.

        Turns the Wi-Fi isolation of the modem on or off: devices on its Wi-Fi do not see each other or the
        computer on USB. The modem is asked for its mode first, and the mode is sent to it in the same request
        only when it reports another one. When the modem cannot be reached, answers an error, or loses the
        answer and then does not report the new mode, the mode stays as it was and the answer is 400
        DONGLE_WIFI_API_EXCEPTION. When the connection drops while the modem runs its isolation script, the
        modem is asked again until 25 seconds after the mode was sent. One change of the mode at a time per
        modem: a request waits up to 10 seconds for another change of it (or its check after a connection of
        the modem), then answers 400 DONGLE_WIFI_API_EXCEPTION. On a loaded modem the request takes up to 45
        seconds, up to 55 with that wait. Shown as dongle_setting.is_wifi_isolation_enabled in GET /dongle.
        Available from modem firmware 5.1.0; with older firmware the mode is only saved and the answer is 200:
        the modem gets it when it connects with 5.1.0 or newer.

        Args:
          dongle_id: ID of the dongle
          is_enabled: Isolate (true) or not (false) the devices on the Wi-Fi of the modem from each other and from
                the computer on USB

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_SETTING_NOT_FOUND,
        DONGLE_WIFI_API_EXCEPTION.

        Capability the role of an organization API key needs: ``device.manage``.

        Needs modem firmware 5.1.0 or later.
        """
        data = self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}/setting/wifi-isolation",
            body={"is_enabled": is_enabled},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def update_usb_gateway(
        self,
        dongle_id: int,
        *,
        is_enabled: bool,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set USB gateway mode.

        Makes the modem the gateway of the computer plugged into it over USB, or not; off by default; shown as
        dongle_setting.is_usb_gateway_enabled in GET /dongle. The value is sent to the modem at once: if the
        modem cannot be reached or rejects the command, the saved value is put back (400
        DONGLE_SETTING_API_EXCEPTION); if the firmware of the modem cannot turn the gateway off, it is put
        back too (400 DONGLE_SETTING_USB_GATEWAY_NOT_SUPPORTED). When the answer of the modem is lost, the
        modem is asked again for up to 25 seconds after the value was sent: a modem that reports the new value
        has taken it. The modem takes the setting with a reboot: after a change it reboots to apply it, even
        while a reboot is already in progress (dongle_online_status 7 while it reboots). A value equal to the
        saved one is checked with the modem; it is sent, and applied by a reboot, only when the modem reports
        another one. When the modem cannot be reached for that check, the answer is 400
        DONGLE_SETTING_API_EXCEPTION as well. The modem reports the mode it has saved, not the one in effect:
        to apply a mode it has saved, reboot it (POST /dongle/{dongle_id}/reboot). A modem that has lost the
        saved mode (a reset, a reflash) gets it back after it connects and reboots to apply it, at most once a
        day. One change of the mode at a time per modem: a request waits up to 10 seconds for another change
        of it (or its check after a connection of the modem), then answers 400 DONGLE_SETTING_API_EXCEPTION.
        Available from modem firmware 5.1.0; older firmware answers 400 DONGLE_SETTING_API_EXCEPTION.

        Args:
          dongle_id: ID of the dongle
          is_enabled: True: the computer on USB goes online through the modem, with its default route and DNS.
                False (the default): the modem gives the computer an address only, without a gateway and
                DNS, and the computer keeps its own uplink.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_SETTING_NOT_FOUND,
        DONGLE_SETTING_API_EXCEPTION, DONGLE_SETTING_USB_GATEWAY_NOT_SUPPORTED.

        Capability the role of an organization API key needs: ``device.manage``.

        Needs modem firmware 5.1.0 or later.
        """
        data = self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}/setting/usb-gateway",
            body={"is_enabled": is_enabled},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def set_number(
        self,
        dongle_id: int,
        *,
        number: str,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set modem number.

        Accepted asynchronously: the number is verified through the dongle and stored on success; 200 means
        queued. The number is normalised to E.164: `+7 (993) 611-51-89` is checked, gets the verification SMS
        and is stored as `+79936115189`. A number stored before 1.10.0 may keep its formatting.

        Args:
          dongle_id: ID of the dongle
          number: Phone number in international format. Formatting is removed. A number without a plus is read as
                dialled in the country of the mobile network of the modem (`8 (993) 611-51-89` on a
                Russian SIM is `+79936115189`); in a country whose national numbers follow a trunk prefix,
                digits that start with its country code are read with it (`49 151 12345678` on a German
                SIM is `+4915112345678`). A number that is none there, or one on a modem that has not
                reported a network, is read with the country code, an international call prefix (00, 011,
                0011, 09 or 810) in place of the plus read as the plus (`00 44 7400 123456` is
                `+447400123456`). Write a number of another country, and the number of a SIM roaming
                abroad, with the plus: without it, digits that are also a number of the country of the
                network are read as that number. After a SIM of another country is put in, the modem keeps
                the network of the previous SIM until the number of the new one is determined: write that
                number with the plus as well, as a national one is read in the country of the previous SIM
                and is usually refused. A trunk prefix after the country code is dropped (`+44 (0)7400
                123456` is `+447400123456`). The number of a SIM is a plus and digits: a short code
                (`900`, `123456`), an extension (`x123`) or letters are refused.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_MANUAL_PHONE_DETERMINATION_NUMBER_EXCEPTION,
        DONGLE_MANUAL_PHONE_DETERMINATION_ALREADY_IN_PROGRESS_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_SIM_NOT_INSERTED_EXCEPTION.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}/number",
            body={"number": number},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def get(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> Dongle:
        """
        Get modem.

        One modem of the account with its counters and hardware identity.

        Args:
          dongle_id: Identifier in the path

        Error codes (``error_message``): DONGLE_ERROR_DONGLE_NOT_FOUND.

        Capability the role of an organization API key needs: ``device.view``.
        """
        data = self._client._request(
            "GET",
            f"/dongle/{path_param(dongle_id)}",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(Dongle, construct_type(Dongle, data))

    def update(
        self,
        dongle_id: int,
        *,
        name: Union[str, NotGiven] = NOT_GIVEN,
        number: Union[str, NotGiven] = NOT_GIVEN,
        is_mute_incoming_call: Union[bool, NotGiven] = NOT_GIVEN,
        dongle_call_type_id: Union[int, NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> Dongle:
        """
        Update modem.

        Only the listed body fields are read; unknown fields are ignored. An omitted field keeps its value.
        The billing fields tariff_package_id, is_tariff_package_enabled, order_dongle_id, is_deleted and
        is_active and the field imei_fake are outside the public API: a body with any of them is refused as a
        whole with 403 PUBLIC_API_FIELD_FORBIDDEN, whatever the role of the key. Switching dongle_call_type_id
        to 1 (SIP) takes the call scenario off the modem first: a modem that does not take it off answers 400
        DONGLE_ERROR_CALL_SCENARIO_NOT_REMOVED, and nothing is changed.

        Args:
          dongle_id: Identifier in the path
          name: Display name of the modem; an empty name, or one of spaces only, answers 400
                REQUEST_VALIDATION_EXCEPTION.
          number: Phone number of the SIM in international format. Omit the field to keep the current number: null
                does not clear it. A number of a SIM written with a plus, or with 00 in place of it, is
                stored in E.164 (`+7 (993) 611-51-89` and `00 7 993 611 51 89` are `+79936115189`); any
                other value, digits without them included, is stored as sent: this operation sends no
                verification SMS that would tell in which country to read such digits, and refuses no
                number. Other international call prefixes (011, 09, 810) do not count here, as national
                numbers of other countries start with them: `093 904 29 27`, a Ukrainian number, is stored
                as sent, not as the Italian `+39042927`.
          is_mute_incoming_call: Reject incoming calls on the modem.
          dongle_call_type_id: How incoming calls are handled: 1 - SIP (softphone), 2 - call scenario.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_ERROR_DONGLE_NOT_FOUND,
        DONGLE_ERROR_CALL_SCENARIO_NOT_REMOVED, PUBLIC_API_FIELD_FORBIDDEN,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}",
            body={
                "name": name,
                "number": number,
                "is_mute_incoming_call": is_mute_incoming_call,
                "dongle_call_type_id": dongle_call_type_id,
            },
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return cast(Dongle, construct_type(Dongle, data))

    def get_network_info(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> DongleNetworkInfo:
        """
        Get modem network info.

        Asks the online modem for its radio state and returns it in the answer: networks, roaming, network
        type and signal. DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_HTTP_RESPONSE and
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_INVALID_CONTENT mean the modem did not answer or answered
        malformed data: a temporary state, the request can be repeated.

        Args:
          dongle_id: Identifier in the path

        Error codes (``error_message``): DONGLE_ERROR_DONGLE_NOT_FOUND,
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_HTTP_RESPONSE,
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_INVALID_CONTENT,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.view``.
        """
        data = self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/mobile-network-info",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        result = data.get("result") if isinstance(data, dict) else data
        return cast(DongleNetworkInfo, construct_type(DongleNetworkInfo, result))

    def get_sim_identifiers(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> DongleSimIdentifiers:
        """
        Get modem SIM identifiers.

        Asks the online modem for the identifiers of its SIM card and returns them in the answer.
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_HTTP_RESPONSE and
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_INVALID_CONTENT mean the modem did not answer or answered
        malformed data: a temporary state, the request can be repeated.

        Args:
          dongle_id: Identifier in the path

        Error codes (``error_message``): DONGLE_ERROR_DONGLE_NOT_FOUND,
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_HTTP_RESPONSE,
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_INVALID_CONTENT,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.view``.
        """
        data = self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/mobile-network-ids",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        result = data.get("result") if isinstance(data, dict) else data
        return cast(DongleSimIdentifiers, construct_type(DongleSimIdentifiers, result))

    def list_statistics(
        self,
        dongle_id: int,
        *,
        from_: Union[str, datetime.datetime, NotGiven] = NOT_GIVEN,
        to: Union[str, datetime.datetime, NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> List[DongleStatistic]:
        """
        List modem traffic statistics.

        Traffic samples of the modem: read and write are the byte counters reported for the sample taken at
        time. Oldest first: sorted by time ascending. Without from and to the whole history is returned.

        Args:
          dongle_id: Identifier in the path
          from_: Samples taken after this moment (exclusive). `YYYY-MM-DD HH:MM:SS` in UTC or an RFC 3339
                date-time with an offset (`2020-01-01T00:00:00Z`, `2020-01-01T03:00:00+03:00`, fractional
                seconds allowed); any other value answers 400 PARSING_DATE_TIME_EXCEPTION.
          to: Samples taken before this moment (exclusive). `YYYY-MM-DD HH:MM:SS` in UTC or an RFC 3339 date-time
                with an offset (`2020-01-01T00:00:00Z`, `2020-01-01T03:00:00+03:00`, fractional seconds
                allowed); any other value answers 400 PARSING_DATE_TIME_EXCEPTION.

        Error codes (``error_message``): PARSING_DATE_TIME_EXCEPTION, DONGLE_ERROR_DONGLE_NOT_FOUND,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.view``.
        """
        data = self._client._request(
            "GET",
            f"/dongle/{path_param(dongle_id)}/statistic",
            query={"from": from_, "to": to},
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(
            List[DongleStatistic], construct_type(List[DongleStatistic], data if isinstance(data, list) else [])
        )


class AsyncDonglesResource(AsyncAPIResource):
    """Modems of the account and their commands: reboot, Wi-Fi, Wi-Fi extender, number, network info."""

    async def list(
        self,
        *,
        page: Union[int, NotGiven] = NOT_GIVEN,
        limit: Union[int, NotGiven] = NOT_GIVEN,
        dongle_ids: Union[Iterable[int], NotGiven] = NOT_GIVEN,
        order_by: Union[str, NotGiven] = NOT_GIVEN,
        order: Union[Literal["asc", "desc"], NotGiven] = NOT_GIVEN,
        is_active: Union[bool, NotGiven] = NOT_GIVEN,
        is_short: Union[bool, NotGiven] = NOT_GIVEN,
        is_tariff_package_active: Union[bool, NotGiven] = NOT_GIVEN,
        is_tariff_package_enabled: Union[bool, NotGiven] = NOT_GIVEN,
        dongle_call_type_ids: Union[Iterable[int], NotGiven] = NOT_GIVEN,
        name: Union[str, NotGiven] = NOT_GIVEN,
        number: Union[str, NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> AsyncPage[DongleListItem]:
        """
        List modems.

        Modems of the account. In full mode every field of the Dongle schema that the list serves is returned;
        dongle_setting and public_vpn_server are present in full mode only. The cheapest call is GET
        /dongle?is_short=1&limit=1: use it to check that an API key works. Newest first by default (created_at
        descending, then the id descending).

        Args:
          page: Page number, 0-based.
          limit: Number of items per page, 1 to 1000.
          dongle_ids: Array of integers representing dongle IDs
          order_by: Attribute to sort by, sent together with order. One of: dongleId, name, number, createdAt,
                updatedAt, activatedAt, lastOnlineAt, isActive, isTariffPackageActive, tariffPackageEnd,
                recentOutgoingSmsCount, recentOutgoingCallCount.
          order: Sort direction, sent together with order_by. Without order_by and order the list is newest first:
                created_at descending, then the id descending.
          is_active: Filter by dongle active flag
          is_short: Short mode: only dongle_id, name, number, is_trial, is_tariff_package_active, is_lifetime,
                dongle_online_status, dongle_online_error_code_id, dongle_call_type_id,
                is_wifi_extender_processing and is_sim_inserted per modem; the cheapest call, also fit to
                check that the key works.
          is_tariff_package_active: Filter by an active subscription.
          is_tariff_package_enabled: Filter by an enabled subscription.
          dongle_call_type_ids: Filter by how incoming calls are handled: 1 - SIP, 2 - call scenario
          name: Filter by a fragment of the name, case-insensitive.
          number: Filter by a fragment of the phone number.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION.

        Capability the role of an organization API key needs: ``device.view``.
        """
        return await self._client._get_page(
            "/dongle",
            query={
                "page": page,
                "limit": limit,
                "dongle_ids[]": dongle_ids,
                "order_by": order_by,
                "order": order,
                "is_active": is_active,
                "is_short": is_short,
                "is_tariff_package_active": is_tariff_package_active,
                "is_tariff_package_enabled": is_tariff_package_enabled,
                "dongle_call_type_ids[]": dongle_call_type_ids,
                "name": name,
                "number": number,
            },
            item_key="dongles",
            item_type=DongleListItem,
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )

    async def reboot(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Reboot modem.

        200 means the reboot is accepted, not done: dongle_online_status becomes 7 (REBOOTING) at once and
        goes back to an online or offline status when the modem returns. A repeated call while a reboot is in
        progress (about 180 s for the API stage, then the SMS stage) is a no-op that also answers 200. The
        reboot is accepted regardless of the online state (the subscription is needed, see Subscription);
        track progress through dongle_online_status in GET /dongle or GET /dongle/{dongle_id}.

        Args:
          dongle_id: Identifier in the path

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/reboot",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def get_wifi_clients(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> DongleWifiClientList:
        """
        List devices on modem Wi-Fi.

        Devices connected to the Wi-Fi hotspot of the modem. The modem is asked only when this is called; its
        answer, a failure included, is kept for 20 seconds: a call within that time gets it without asking the
        modem again, and updated_at tells when the modem answered. Turning Wi-Fi on or off and new Wi-Fi
        credentials drop the kept answer. The computer on USB is not in the list. Available from modem
        firmware 4.5.8; older firmware answers 409 DONGLE_WIFI_CLIENT_LIST_NOT_SUPPORTED_EXCEPTION.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_CLIENT_LIST_DONGLE_OFFLINE_EXCEPTION, DONGLE_WIFI_CLIENT_LIST_DONGLE_BUSY_EXCEPTION,
        DONGLE_WIFI_CLIENT_LIST_NOT_SUPPORTED_EXCEPTION, DONGLE_WIFI_CLIENT_LIST_DONGLE_UNAVAILABLE_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``network.view``.

        Needs modem firmware 4.5.8 or later.
        """
        data = await self._client._request(
            "GET",
            f"/dongle/{path_param(dongle_id)}/wifi/clients",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(DongleWifiClientList, construct_type(DongleWifiClientList, data))

    async def enable_wifi(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Enable modem Wi-Fi.

        Turns the Wi-Fi hotspot of the modem on; the modem must be online. Answers {"status": true} when the
        command is accepted; is_hotspot_enable in GET /dongle/{dongle_id} follows once the modem applied it.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_ALREADY_IN_THE_SAME_STATUS_EXCEPTION, DONGLE_API_CONNECTION_EXCEPTION,
        DONGLE_API_HTTP_RESPONSE_EXCEPTION, BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi/enable",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def disable_wifi(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Disable modem Wi-Fi.

        Turns the Wi-Fi hotspot of the modem off; the modem must be online. Answers {"status": true} when the
        command is accepted.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_ALREADY_IN_THE_SAME_STATUS_EXCEPTION, DONGLE_API_CONNECTION_EXCEPTION,
        DONGLE_API_HTTP_RESPONSE_EXCEPTION, BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi/disable",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def set_wifi_credentials(
        self,
        dongle_id: int,
        *,
        hotspot_name: str,
        hotspot_password: str,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set modem Wi-Fi credentials.

        Sets the name and the password of the Wi-Fi hotspot of the modem.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_INVALID_SSID_EXCEPTION, DONGLE_WIFI_INVALID_PASSWORD_EXCEPTION, DONGLE_WIFI_API_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi/credentials",
            body={"hotspot_name": hotspot_name, "hotspot_password": hotspot_password},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def enable_wifi_extender(
        self,
        dongle_id: int,
        *,
        ssid: str,
        password: str,
        wifi_extender_mode: int,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Enable Wi-Fi extender.

        Connects the modem to an external Wi-Fi network as a client (extender mode); the modem must be online.
        is_wifi_extender_processing is true in GET /dongle while the modem applies the command. A 200 response
        means the modem accepted the command, not that it has been applied, because the modem switches its
        network after answering, so the result arrives asynchronously as the push event
        dongle_wifi_extender_processing_success or dongle_wifi_extender_processing_error. If the command was
        written to the modem but the modem did not answer in time, the response is still 200 and the outcome
        is reported the same way, by the modem's status webhook or, if none arrives, within about 3 minutes
        from the modem state saved on the server. If the command could not be sent at all, the response is 400
        DONGLE_API_CONNECTION_EXCEPTION.

        Args:
          dongle_id: ID of the dongle
          wifi_extender_mode: 2=ENABLED, 3=ENABLED_COMBINED

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_WIFI_EXTENDER_LOCKED_EXCEPTION,
        DONGLE_API_CONNECTION_EXCEPTION, DONGLE_API_HTTP_RESPONSE_EXCEPTION.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi-extender/enable",
            body={"ssid": ssid, "password": password, "wifi_extender_mode": wifi_extender_mode},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def disable_wifi_extender(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Disable Wi-Fi extender.

        Disconnects the modem from the external Wi-Fi network; the modem must be online.
        is_wifi_extender_processing is true in GET /dongle while the modem applies the command. A 200 response
        means the modem accepted the command, not that it has been applied, because the modem switches its
        network after answering, so the result arrives asynchronously as the push event
        dongle_wifi_extender_processing_success or dongle_wifi_extender_processing_error. If the command was
        written to the modem but the modem did not answer in time, the response is still 200 and the outcome
        is reported the same way, by the modem's status webhook or, if none arrives, within about 3 minutes
        from the modem state saved on the server. If the command could not be sent at all, the response is 400
        DONGLE_API_CONNECTION_EXCEPTION.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_WIFI_EXTENDER_LOCKED_EXCEPTION, DONGLE_API_CONNECTION_EXCEPTION,
        DONGLE_API_HTTP_RESPONSE_EXCEPTION, BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi-extender/disable",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def scan_wifi_networks(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Scan Wi-Fi networks.

        Asks the modem to scan the Wi-Fi networks around it; the modem must be online.

        Args:
          dongle_id: ID of the dongle

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_API_CONNECTION_EXCEPTION,
        DONGLE_API_HTTP_RESPONSE_EXCEPTION.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/wifi-extender/networks",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def update_offline_notification(
        self,
        dongle_id: int,
        *,
        is_enabled: bool,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set offline notification.

        Turns the e-mail to the owner about the modem going offline on or off; shown as
        dongle_setting.is_offline_notification_enabled in GET /dongle.

        Args:
          dongle_id: ID of the dongle
          is_enabled: Enable (true) or disable (false) email when the modem goes offline

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_SETTING_NOT_FOUND, BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}/setting/offline-notification",
            body={"is_enabled": is_enabled},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def update_wifi_isolation(
        self,
        dongle_id: int,
        *,
        is_enabled: bool,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set Wi-Fi isolation.

        Turns the Wi-Fi isolation of the modem on or off: devices on its Wi-Fi do not see each other or the
        computer on USB. The modem is asked for its mode first, and the mode is sent to it in the same request
        only when it reports another one. When the modem cannot be reached, answers an error, or loses the
        answer and then does not report the new mode, the mode stays as it was and the answer is 400
        DONGLE_WIFI_API_EXCEPTION. When the connection drops while the modem runs its isolation script, the
        modem is asked again until 25 seconds after the mode was sent. One change of the mode at a time per
        modem: a request waits up to 10 seconds for another change of it (or its check after a connection of
        the modem), then answers 400 DONGLE_WIFI_API_EXCEPTION. On a loaded modem the request takes up to 45
        seconds, up to 55 with that wait. Shown as dongle_setting.is_wifi_isolation_enabled in GET /dongle.
        Available from modem firmware 5.1.0; with older firmware the mode is only saved and the answer is 200:
        the modem gets it when it connects with 5.1.0 or newer.

        Args:
          dongle_id: ID of the dongle
          is_enabled: Isolate (true) or not (false) the devices on the Wi-Fi of the modem from each other and from
                the computer on USB

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_SETTING_NOT_FOUND,
        DONGLE_WIFI_API_EXCEPTION.

        Capability the role of an organization API key needs: ``device.manage``.

        Needs modem firmware 5.1.0 or later.
        """
        data = await self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}/setting/wifi-isolation",
            body={"is_enabled": is_enabled},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def update_usb_gateway(
        self,
        dongle_id: int,
        *,
        is_enabled: bool,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set USB gateway mode.

        Makes the modem the gateway of the computer plugged into it over USB, or not; off by default; shown as
        dongle_setting.is_usb_gateway_enabled in GET /dongle. The value is sent to the modem at once: if the
        modem cannot be reached or rejects the command, the saved value is put back (400
        DONGLE_SETTING_API_EXCEPTION); if the firmware of the modem cannot turn the gateway off, it is put
        back too (400 DONGLE_SETTING_USB_GATEWAY_NOT_SUPPORTED). When the answer of the modem is lost, the
        modem is asked again for up to 25 seconds after the value was sent: a modem that reports the new value
        has taken it. The modem takes the setting with a reboot: after a change it reboots to apply it, even
        while a reboot is already in progress (dongle_online_status 7 while it reboots). A value equal to the
        saved one is checked with the modem; it is sent, and applied by a reboot, only when the modem reports
        another one. When the modem cannot be reached for that check, the answer is 400
        DONGLE_SETTING_API_EXCEPTION as well. The modem reports the mode it has saved, not the one in effect:
        to apply a mode it has saved, reboot it (POST /dongle/{dongle_id}/reboot). A modem that has lost the
        saved mode (a reset, a reflash) gets it back after it connects and reboots to apply it, at most once a
        day. One change of the mode at a time per modem: a request waits up to 10 seconds for another change
        of it (or its check after a connection of the modem), then answers 400 DONGLE_SETTING_API_EXCEPTION.
        Available from modem firmware 5.1.0; older firmware answers 400 DONGLE_SETTING_API_EXCEPTION.

        Args:
          dongle_id: ID of the dongle
          is_enabled: True: the computer on USB goes online through the modem, with its default route and DNS.
                False (the default): the modem gives the computer an address only, without a gateway and
                DNS, and the computer keeps its own uplink.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_SETTING_NOT_FOUND,
        DONGLE_SETTING_API_EXCEPTION, DONGLE_SETTING_USB_GATEWAY_NOT_SUPPORTED.

        Capability the role of an organization API key needs: ``device.manage``.

        Needs modem firmware 5.1.0 or later.
        """
        data = await self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}/setting/usb-gateway",
            body={"is_enabled": is_enabled},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def set_number(
        self,
        dongle_id: int,
        *,
        number: str,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Set modem number.

        Accepted asynchronously: the number is verified through the dongle and stored on success; 200 means
        queued. The number is normalised to E.164: `+7 (993) 611-51-89` is checked, gets the verification SMS
        and is stored as `+79936115189`. A number stored before 1.10.0 may keep its formatting.

        Args:
          dongle_id: ID of the dongle
          number: Phone number in international format. Formatting is removed. A number without a plus is read as
                dialled in the country of the mobile network of the modem (`8 (993) 611-51-89` on a
                Russian SIM is `+79936115189`); in a country whose national numbers follow a trunk prefix,
                digits that start with its country code are read with it (`49 151 12345678` on a German
                SIM is `+4915112345678`). A number that is none there, or one on a modem that has not
                reported a network, is read with the country code, an international call prefix (00, 011,
                0011, 09 or 810) in place of the plus read as the plus (`00 44 7400 123456` is
                `+447400123456`). Write a number of another country, and the number of a SIM roaming
                abroad, with the plus: without it, digits that are also a number of the country of the
                network are read as that number. After a SIM of another country is put in, the modem keeps
                the network of the previous SIM until the number of the new one is determined: write that
                number with the plus as well, as a national one is read in the country of the previous SIM
                and is usually refused. A trunk prefix after the country code is dropped (`+44 (0)7400
                123456` is `+447400123456`). The number of a SIM is a plus and digits: a short code
                (`900`, `123456`), an extension (`x123`) or letters are refused.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        DONGLE_MANUAL_PHONE_DETERMINATION_NUMBER_EXCEPTION,
        DONGLE_MANUAL_PHONE_DETERMINATION_ALREADY_IN_PROGRESS_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, DONGLE_SIM_NOT_INSERTED_EXCEPTION.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}/number",
            body={"number": number},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def get(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> Dongle:
        """
        Get modem.

        One modem of the account with its counters and hardware identity.

        Args:
          dongle_id: Identifier in the path

        Error codes (``error_message``): DONGLE_ERROR_DONGLE_NOT_FOUND.

        Capability the role of an organization API key needs: ``device.view``.
        """
        data = await self._client._request(
            "GET",
            f"/dongle/{path_param(dongle_id)}",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(Dongle, construct_type(Dongle, data))

    async def update(
        self,
        dongle_id: int,
        *,
        name: Union[str, NotGiven] = NOT_GIVEN,
        number: Union[str, NotGiven] = NOT_GIVEN,
        is_mute_incoming_call: Union[bool, NotGiven] = NOT_GIVEN,
        dongle_call_type_id: Union[int, NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> Dongle:
        """
        Update modem.

        Only the listed body fields are read; unknown fields are ignored. An omitted field keeps its value.
        The billing fields tariff_package_id, is_tariff_package_enabled, order_dongle_id, is_deleted and
        is_active and the field imei_fake are outside the public API: a body with any of them is refused as a
        whole with 403 PUBLIC_API_FIELD_FORBIDDEN, whatever the role of the key. Switching dongle_call_type_id
        to 1 (SIP) takes the call scenario off the modem first: a modem that does not take it off answers 400
        DONGLE_ERROR_CALL_SCENARIO_NOT_REMOVED, and nothing is changed.

        Args:
          dongle_id: Identifier in the path
          name: Display name of the modem; an empty name, or one of spaces only, answers 400
                REQUEST_VALIDATION_EXCEPTION.
          number: Phone number of the SIM in international format. Omit the field to keep the current number: null
                does not clear it. A number of a SIM written with a plus, or with 00 in place of it, is
                stored in E.164 (`+7 (993) 611-51-89` and `00 7 993 611 51 89` are `+79936115189`); any
                other value, digits without them included, is stored as sent: this operation sends no
                verification SMS that would tell in which country to read such digits, and refuses no
                number. Other international call prefixes (011, 09, 810) do not count here, as national
                numbers of other countries start with them: `093 904 29 27`, a Ukrainian number, is stored
                as sent, not as the Italian `+39042927`.
          is_mute_incoming_call: Reject incoming calls on the modem.
          dongle_call_type_id: How incoming calls are handled: 1 - SIP (softphone), 2 - call scenario.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_ERROR_DONGLE_NOT_FOUND,
        DONGLE_ERROR_CALL_SCENARIO_NOT_REMOVED, PUBLIC_API_FIELD_FORBIDDEN,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.manage``.
        """
        data = await self._client._request(
            "PUT",
            f"/dongle/{path_param(dongle_id)}",
            body={
                "name": name,
                "number": number,
                "is_mute_incoming_call": is_mute_incoming_call,
                "dongle_call_type_id": dongle_call_type_id,
            },
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return cast(Dongle, construct_type(Dongle, data))

    async def get_network_info(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> DongleNetworkInfo:
        """
        Get modem network info.

        Asks the online modem for its radio state and returns it in the answer: networks, roaming, network
        type and signal. DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_HTTP_RESPONSE and
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_INVALID_CONTENT mean the modem did not answer or answered
        malformed data: a temporary state, the request can be repeated.

        Args:
          dongle_id: Identifier in the path

        Error codes (``error_message``): DONGLE_ERROR_DONGLE_NOT_FOUND,
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_HTTP_RESPONSE,
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_INVALID_CONTENT,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.view``.
        """
        data = await self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/mobile-network-info",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        result = data.get("result") if isinstance(data, dict) else data
        return cast(DongleNetworkInfo, construct_type(DongleNetworkInfo, result))

    async def get_sim_identifiers(
        self,
        dongle_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> DongleSimIdentifiers:
        """
        Get modem SIM identifiers.

        Asks the online modem for the identifiers of its SIM card and returns them in the answer.
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_HTTP_RESPONSE and
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_INVALID_CONTENT mean the modem did not answer or answered
        malformed data: a temporary state, the request can be repeated.

        Args:
          dongle_id: Identifier in the path

        Error codes (``error_message``): DONGLE_ERROR_DONGLE_NOT_FOUND,
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_HTTP_RESPONSE,
        DONGLE_MANAGEMENT_API_ERROR_IDENTIFIER_INVALID_CONTENT,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.view``.
        """
        data = await self._client._request(
            "POST",
            f"/dongle/{path_param(dongle_id)}/mobile-network-ids",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        result = data.get("result") if isinstance(data, dict) else data
        return cast(DongleSimIdentifiers, construct_type(DongleSimIdentifiers, result))

    async def list_statistics(
        self,
        dongle_id: int,
        *,
        from_: Union[str, datetime.datetime, NotGiven] = NOT_GIVEN,
        to: Union[str, datetime.datetime, NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> List[DongleStatistic]:
        """
        List modem traffic statistics.

        Traffic samples of the modem: read and write are the byte counters reported for the sample taken at
        time. Oldest first: sorted by time ascending. Without from and to the whole history is returned.

        Args:
          dongle_id: Identifier in the path
          from_: Samples taken after this moment (exclusive). `YYYY-MM-DD HH:MM:SS` in UTC or an RFC 3339
                date-time with an offset (`2020-01-01T00:00:00Z`, `2020-01-01T03:00:00+03:00`, fractional
                seconds allowed); any other value answers 400 PARSING_DATE_TIME_EXCEPTION.
          to: Samples taken before this moment (exclusive). `YYYY-MM-DD HH:MM:SS` in UTC or an RFC 3339 date-time
                with an offset (`2020-01-01T00:00:00Z`, `2020-01-01T03:00:00+03:00`, fractional seconds
                allowed); any other value answers 400 PARSING_DATE_TIME_EXCEPTION.

        Error codes (``error_message``): PARSING_DATE_TIME_EXCEPTION, DONGLE_ERROR_DONGLE_NOT_FOUND,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``device.view``.
        """
        data = await self._client._request(
            "GET",
            f"/dongle/{path_param(dongle_id)}/statistic",
            query={"from": from_, "to": to},
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(
            List[DongleStatistic], construct_type(List[DongleStatistic], data if isinstance(data, list) else [])
        )
