# File generated from spec/openapi.yaml by scripts/generate.py. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Union, cast

from .._models import construct_type
from .._resource import AsyncAPIResource, SyncAPIResource
from .._types import NOT_GIVEN, Body, Headers, NotGiven, Query, Timeout
from ..types import OrganizationSigningSecret, OrganizationWebhook

__all__ = ["WebhooksResource", "AsyncWebhooksResource"]


class WebhooksResource(SyncAPIResource):
    """The modem webhook of the organization and the signing secret of the requests Teleleo sends to the client."""

    def get(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationWebhook:
        """
        Get the modem webhook.

        The webhook of the organization of the key: the URL that gets dongle.offline and dongle.online of its
        modems (see Webhooks and request signing). url is null when the webhook is off and when the role of
        the key has no automation.manage.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_WEBHOOK_UNAVAILABLE.

        Capability the role of an organization API key needs: ``automation.view``.
        """
        data = self._client._request(
            "GET",
            "/organization/webhook",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationWebhook, construct_type(OrganizationWebhook, data))

    def set(
        self,
        *,
        url: str,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationWebhook:
        """
        Set the modem webhook.

        Sets the URL that gets dongle.offline and dongle.online of the modems of the organization, switching
        the webhook on (see Webhooks and request signing). url must be an http or https URL of a public host
        (no percent-encoding in the host), at most 2048 characters, otherwise 400
        ORGANIZATION_WEBHOOK_URL_INVALID. A new URL cancels the deliveries still waiting for the old one.

        Args:
          url: An http or https URL of a public host, at most 2048 characters.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, ORGANIZATION_WEBHOOK_URL_INVALID,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, ORGANIZATION_WEBHOOK_UNAVAILABLE.

        Capability the role of an organization API key needs: ``automation.manage``.
        """
        data = self._client._request(
            "PUT",
            "/organization/webhook",
            body={"url": url},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return cast(OrganizationWebhook, construct_type(OrganizationWebhook, data))

    def delete(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationWebhook:
        """
        Switch the modem webhook off.

        Switches the webhook of the organization off and cancels the deliveries still waiting. The answer is
        the switched-off webhook.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_WEBHOOK_UNAVAILABLE.

        Capability the role of an organization API key needs: ``automation.manage``.
        """
        data = self._client._request(
            "DELETE",
            "/organization/webhook",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationWebhook, construct_type(OrganizationWebhook, data))

    def get_signing_secret(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationSigningSecret:
        """
        Get the signing secret.

        The secret the requests of the organization are signed with: the modem webhook, HTTP redirections and
        the SMS status callback (see Webhooks and request signing). is_enabled is false and secret null when
        the organization has none.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_SIGNING_SECRET_UNAVAILABLE.

        Capability the role of an organization API key needs: ``api_key.manage``.
        """
        data = self._client._request(
            "GET",
            "/organization/signing-secret",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationSigningSecret, construct_type(OrganizationSigningSecret, data))

    def rotate_signing_secret(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationSigningSecret:
        """
        Issue or rotate the signing secret.

        Issues the signing secret of the organization, or replaces it with a new one. After a replacement the
        requests carry a second signature made with the previous secret for 24 hours
        (previous_secret_expires_at), so the receiver can switch to the new secret without losing requests.
        The answer carries the new secret.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_SIGNING_SECRET_UNAVAILABLE.

        Capability the role of an organization API key needs: ``api_key.manage``.
        """
        data = self._client._request(
            "POST",
            "/organization/signing-secret",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationSigningSecret, construct_type(OrganizationSigningSecret, data))

    def delete_signing_secret(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationSigningSecret:
        """
        Switch request signing off.

        Deletes every signing secret of the organization, the previous one included: requests go out without
        the signature headers, as before. The answer has is_enabled false.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_SIGNING_SECRET_UNAVAILABLE.

        Capability the role of an organization API key needs: ``api_key.manage``.
        """
        data = self._client._request(
            "DELETE",
            "/organization/signing-secret",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationSigningSecret, construct_type(OrganizationSigningSecret, data))


class AsyncWebhooksResource(AsyncAPIResource):
    """The modem webhook of the organization and the signing secret of the requests Teleleo sends to the client."""

    async def get(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationWebhook:
        """
        Get the modem webhook.

        The webhook of the organization of the key: the URL that gets dongle.offline and dongle.online of its
        modems (see Webhooks and request signing). url is null when the webhook is off and when the role of
        the key has no automation.manage.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_WEBHOOK_UNAVAILABLE.

        Capability the role of an organization API key needs: ``automation.view``.
        """
        data = await self._client._request(
            "GET",
            "/organization/webhook",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationWebhook, construct_type(OrganizationWebhook, data))

    async def set(
        self,
        *,
        url: str,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        extra_body: Optional[Body] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationWebhook:
        """
        Set the modem webhook.

        Sets the URL that gets dongle.offline and dongle.online of the modems of the organization, switching
        the webhook on (see Webhooks and request signing). url must be an http or https URL of a public host
        (no percent-encoding in the host), at most 2048 characters, otherwise 400
        ORGANIZATION_WEBHOOK_URL_INVALID. A new URL cancels the deliveries still waiting for the old one.

        Args:
          url: An http or https URL of a public host, at most 2048 characters.

        Error codes (``error_message``): REQUEST_VALIDATION_EXCEPTION, ORGANIZATION_WEBHOOK_URL_INVALID,
        BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE, ORGANIZATION_WEBHOOK_UNAVAILABLE.

        Capability the role of an organization API key needs: ``automation.manage``.
        """
        data = await self._client._request(
            "PUT",
            "/organization/webhook",
            body={"url": url},
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )
        return cast(OrganizationWebhook, construct_type(OrganizationWebhook, data))

    async def delete(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationWebhook:
        """
        Switch the modem webhook off.

        Switches the webhook of the organization off and cancels the deliveries still waiting. The answer is
        the switched-off webhook.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_WEBHOOK_UNAVAILABLE.

        Capability the role of an organization API key needs: ``automation.manage``.
        """
        data = await self._client._request(
            "DELETE",
            "/organization/webhook",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationWebhook, construct_type(OrganizationWebhook, data))

    async def get_signing_secret(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationSigningSecret:
        """
        Get the signing secret.

        The secret the requests of the organization are signed with: the modem webhook, HTTP redirections and
        the SMS status callback (see Webhooks and request signing). is_enabled is false and secret null when
        the organization has none.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_SIGNING_SECRET_UNAVAILABLE.

        Capability the role of an organization API key needs: ``api_key.manage``.
        """
        data = await self._client._request(
            "GET",
            "/organization/signing-secret",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationSigningSecret, construct_type(OrganizationSigningSecret, data))

    async def rotate_signing_secret(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationSigningSecret:
        """
        Issue or rotate the signing secret.

        Issues the signing secret of the organization, or replaces it with a new one. After a replacement the
        requests carry a second signature made with the previous secret for 24 hours
        (previous_secret_expires_at), so the receiver can switch to the new secret without losing requests.
        The answer carries the new secret.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_SIGNING_SECRET_UNAVAILABLE.

        Capability the role of an organization API key needs: ``api_key.manage``.
        """
        data = await self._client._request(
            "POST",
            "/organization/signing-secret",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationSigningSecret, construct_type(OrganizationSigningSecret, data))

    async def delete_signing_secret(
        self,
        *,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> OrganizationSigningSecret:
        """
        Switch request signing off.

        Deletes every signing secret of the organization, the previous one included: requests go out without
        the signature headers, as before. The answer has is_enabled false.

        Error codes (``error_message``): BILLING_ERROR_IDENTIFIER_DONGLE_SUBSCRIPTION_NOT_ACTIVE,
        ORGANIZATION_SIGNING_SECRET_UNAVAILABLE.

        Capability the role of an organization API key needs: ``api_key.manage``.
        """
        data = await self._client._request(
            "DELETE",
            "/organization/signing-secret",
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
        )
        return cast(OrganizationSigningSecret, construct_type(OrganizationSigningSecret, data))
