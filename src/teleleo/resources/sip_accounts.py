# File generated from spec/openapi.yaml by scripts/generate.py. Do not edit by hand.

from __future__ import annotations

from typing import Iterable, List, Optional, Union, cast

from .._models import construct_type
from .._resource import AsyncAPIResource, SyncAPIResource
from .._types import NOT_GIVEN, Body, Headers, NotGiven, Query, Timeout
from .._utils import path_param
from ..types import SipAccount

__all__ = ["SipAccountsResource", "AsyncSipAccountsResource"]


class SipAccountsResource(SyncAPIResource):
    """
    SIP accounts of an integration: people without a Teleleo account who call through chosen modems of the
    organization from a browser or a SIP client.
    """

    def list(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> List[SipAccount]:
        """
        List SIP accounts.

        The SIP accounts this key created, oldest first (sip_account_id ascending), with their passwords.
        Accounts of other keys of the organization are not listed. Not paginated - an organization has at most
        100 accounts. An organization API key only (see SIP accounts of an integration).

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = self._client._request(
            "GET",
            "/sip-account",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        items = data.get("sip_accounts") if isinstance(data, dict) else data
        return cast(List[SipAccount], construct_type(List[SipAccount], items if isinstance(items, list) else []))

    def create(
        self,
        *,
        name: str,
        dongle_ids: Iterable[int],
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> SipAccount:
        """
        Create SIP account.

        Creates a SIP account for one person of the integration and binds it to modems of the organization;
        the server makes the login and the password. The answer carries everything needed to register and call
        (see SIP accounts of an integration). An organization API key only.

        Args:
          name: The name of the person or the place, for the owner of the organization to recognize the account in
                the cabinet. Whitespace and NUL characters at both ends are trimmed; a name without a
                visible character, or with a control character, a line or paragraph separator or a text
                direction control inside, answers 400 REQUEST_VALIDATION_EXCEPTION.
          dongle_ids: Modems of the organization the account calls through and gets the incoming calls of, in the
                order to bind them. May be empty - the account registers but neither calls nor rings. An
                id that is not a live modem of the organization answers 400 DONGLE_NOT_FOUND_EXCEPTION, a
                modem without a SIP login 400 SIP_ACCOUNT_DONGLE_WITHOUT_SIP_LOGIN, a modem without a
                subscription 400 BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        SIP_ACCOUNT_DONGLE_WITHOUT_SIP_LOGIN, SIP_ACCOUNT_LIMIT_REACHED,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = self._client._request(
            "POST",
            "/sip-account",
            body={"name": name, "dongle_ids": dongle_ids},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return cast(SipAccount, construct_type(SipAccount, data))

    def get(
        self,
        sip_account_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> SipAccount:
        """
        Get SIP account.

        One SIP account of this key, with its password. An unknown id or an account of another key answers 400
        SIP_ACCOUNT_NOT_FOUND_EXCEPTION. An organization API key only.

        Args:
          sip_account_id: Identifier in the path

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, SIP_ACCOUNT_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = self._client._request(
            "GET",
            f"/sip-account/{path_param(sip_account_id)}",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(SipAccount, construct_type(SipAccount, data))

    def update(
        self,
        sip_account_id: int,
        *,
        name: Union[str, NotGiven] = NOT_GIVEN,
        dongle_ids: Union[Iterable[int], NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> SipAccount:
        """
        Update SIP account.

        Renames the account, replaces its modems, or both; the password does not change. dongle_ids is the
        whole new set - a modem left out is unbound, a modem that stays keeps its place in the order the
        incoming calls of the modem ring, a new one goes after the others in the order given. An organization
        API key only.

        Args:
          sip_account_id: Identifier in the path
          name: The new name, by the rules of `name` in `POST /sip-account`: whitespace and NUL characters at both
                ends are trimmed; a name without a visible character, or with a control character, a line
                or paragraph separator or a text direction control inside, answers 400
                REQUEST_VALIDATION_EXCEPTION.
          dongle_ids: The whole new set of modems, as in CreateSipAccountRequest; see the operation. May be empty.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, SIP_ACCOUNT_NOT_FOUND_EXCEPTION,
        DONGLE_NOT_FOUND_EXCEPTION, SIP_ACCOUNT_DONGLE_WITHOUT_SIP_LOGIN,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = self._client._request(
            "PUT",
            f"/sip-account/{path_param(sip_account_id)}",
            body={"name": name, "dongle_ids": dongle_ids},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return cast(SipAccount, construct_type(SipAccount, data))

    def delete(
        self,
        sip_account_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Delete SIP account.

        Deletes the account. Its calls and incoming calls stop at once; a device registered with it stays
        registered until its registration expires and cannot register again. The login is never issued again.
        An organization API key only.

        Args:
          sip_account_id: Identifier in the path

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, SIP_ACCOUNT_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = self._client._request(
            "DELETE",
            f"/sip-account/{path_param(sip_account_id)}",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    def regenerate_password(
        self,
        sip_account_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> SipAccount:
        """
        Issue a new SIP account password.

        Issues a new password and answers the account with it. The old password no longer registers or calls;
        a device registered with it keeps getting incoming calls until its registration expires. Put the new
        password into the client right away - the PBX blocks for a while the IP address of a client that keeps
        registering with the old one. An organization API key only.

        Args:
          sip_account_id: Identifier in the path

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, SIP_ACCOUNT_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = self._client._request(
            "POST",
            f"/sip-account/{path_param(sip_account_id)}/password",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(SipAccount, construct_type(SipAccount, data))


class AsyncSipAccountsResource(AsyncAPIResource):
    """
    SIP accounts of an integration: people without a Teleleo account who call through chosen modems of the
    organization from a browser or a SIP client.
    """

    async def list(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> List[SipAccount]:
        """
        List SIP accounts.

        The SIP accounts this key created, oldest first (sip_account_id ascending), with their passwords.
        Accounts of other keys of the organization are not listed. Not paginated - an organization has at most
        100 accounts. An organization API key only (see SIP accounts of an integration).

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = await self._client._request(
            "GET",
            "/sip-account",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        items = data.get("sip_accounts") if isinstance(data, dict) else data
        return cast(List[SipAccount], construct_type(List[SipAccount], items if isinstance(items, list) else []))

    async def create(
        self,
        *,
        name: str,
        dongle_ids: Iterable[int],
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> SipAccount:
        """
        Create SIP account.

        Creates a SIP account for one person of the integration and binds it to modems of the organization;
        the server makes the login and the password. The answer carries everything needed to register and call
        (see SIP accounts of an integration). An organization API key only.

        Args:
          name: The name of the person or the place, for the owner of the organization to recognize the account in
                the cabinet. Whitespace and NUL characters at both ends are trimmed; a name without a
                visible character, or with a control character, a line or paragraph separator or a text
                direction control inside, answers 400 REQUEST_VALIDATION_EXCEPTION.
          dongle_ids: Modems of the organization the account calls through and gets the incoming calls of, in the
                order to bind them. May be empty - the account registers but neither calls nor rings. An
                id that is not a live modem of the organization answers 400 DONGLE_NOT_FOUND_EXCEPTION, a
                modem without a SIP login 400 SIP_ACCOUNT_DONGLE_WITHOUT_SIP_LOGIN, a modem without a
                subscription 400 BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, DONGLE_NOT_FOUND_EXCEPTION,
        SIP_ACCOUNT_DONGLE_WITHOUT_SIP_LOGIN, SIP_ACCOUNT_LIMIT_REACHED,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = await self._client._request(
            "POST",
            "/sip-account",
            body={"name": name, "dongle_ids": dongle_ids},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return cast(SipAccount, construct_type(SipAccount, data))

    async def get(
        self,
        sip_account_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> SipAccount:
        """
        Get SIP account.

        One SIP account of this key, with its password. An unknown id or an account of another key answers 400
        SIP_ACCOUNT_NOT_FOUND_EXCEPTION. An organization API key only.

        Args:
          sip_account_id: Identifier in the path

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, SIP_ACCOUNT_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = await self._client._request(
            "GET",
            f"/sip-account/{path_param(sip_account_id)}",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(SipAccount, construct_type(SipAccount, data))

    async def update(
        self,
        sip_account_id: int,
        *,
        name: Union[str, NotGiven] = NOT_GIVEN,
        dongle_ids: Union[Iterable[int], NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> SipAccount:
        """
        Update SIP account.

        Renames the account, replaces its modems, or both; the password does not change. dongle_ids is the
        whole new set - a modem left out is unbound, a modem that stays keeps its place in the order the
        incoming calls of the modem ring, a new one goes after the others in the order given. An organization
        API key only.

        Args:
          sip_account_id: Identifier in the path
          name: The new name, by the rules of `name` in `POST /sip-account`: whitespace and NUL characters at both
                ends are trimmed; a name without a visible character, or with a control character, a line
                or paragraph separator or a text direction control inside, answers 400
                REQUEST_VALIDATION_EXCEPTION.
          dongle_ids: The whole new set of modems, as in CreateSipAccountRequest; see the operation. May be empty.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, SIP_ACCOUNT_NOT_FOUND_EXCEPTION,
        DONGLE_NOT_FOUND_EXCEPTION, SIP_ACCOUNT_DONGLE_WITHOUT_SIP_LOGIN,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = await self._client._request(
            "PUT",
            f"/sip-account/{path_param(sip_account_id)}",
            body={"name": name, "dongle_ids": dongle_ids},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return cast(SipAccount, construct_type(SipAccount, data))

    async def delete(
        self,
        sip_account_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> bool:
        """
        Delete SIP account.

        Deletes the account. Its calls and incoming calls stop at once; a device registered with it stays
        registered until its registration expires and cannot register again. The login is never issued again.
        An organization API key only.

        Args:
          sip_account_id: Identifier in the path

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, SIP_ACCOUNT_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = await self._client._request(
            "DELETE",
            f"/sip-account/{path_param(sip_account_id)}",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return bool(isinstance(data, dict) and data.get("status"))

    async def regenerate_password(
        self,
        sip_account_id: int,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> SipAccount:
        """
        Issue a new SIP account password.

        Issues a new password and answers the account with it. The old password no longer registers or calls;
        a device registered with it keeps getting incoming calls until its registration expires. Put the new
        password into the client right away - the PBX blocks for a while the IP address of a client that keeps
        registering with the old one. An organization API key only.

        Args:
          sip_account_id: Identifier in the path

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, SIP_ACCOUNT_NOT_FOUND_EXCEPTION,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE.

        Capability the role of an organization API key needs: ``call.make``.
        """
        data = await self._client._request(
            "POST",
            f"/sip-account/{path_param(sip_account_id)}/password",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(SipAccount, construct_type(SipAccount, data))
