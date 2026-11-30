# File generated from spec/openapi.yaml by scripts/generate.py. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Union, cast

from typing_extensions import Literal

from .._models import construct_type
from .._resource import AsyncAPIResource, SyncAPIResource
from .._types import NOT_GIVEN, Headers, NotGiven, Query, Timeout
from ..types import PlanCatalog

__all__ = ["PlansResource", "AsyncPlansResource"]


class PlansResource(SyncAPIResource):
    """Prices of Teleleo: the subscriptions of the cabinet and the products of the store. Public, without a key."""

    def get_catalog(
        self,
        *,
        currency: Union[Literal["GBP", "EUR"], NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> PlanCatalog:
        """
        List plans and prices.

        The prices of Teleleo and what each plan or product includes, in one currency: the subscriptions of
        the cabinet (monthly and yearly, paid per modem) and the products of the store (the modem alone and
        the modem with months of subscription). Public, the one operation without a key: no auth-key is
        needed, but a key sent with it must be valid, or the answer is 401. A subscription costs what the
        cabinet charges for it; a product costs what the store asks in that currency, with the store page in
        url. The answer is cached for 5 minutes, so a new price shows within 5 minutes. When the prices cannot
        be read, the last good answer is served for up to 24 hours (updated_at tells how old it is); with
        none, 503 PLAN_CATALOG_UNAVAILABLE.

        Args:
          currency: The currency of the prices. Any other value answers 400 PLAN_CURRENCY_NOT_SUPPORTED.

        Error codes (``error_message``): PLAN_CURRENCY_NOT_SUPPORTED, PLAN_CATALOG_UNAVAILABLE.

        Needs no API key: a client created without one can call it. A key the client has is sent, and the API
        answers 401 (``AuthenticationError``) when that key is not valid.
        """
        data = self._client._request(
            "GET",
            "/plan",
            query={"currency": currency},
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
            requires_key=False,
        )
        return cast(PlanCatalog, construct_type(PlanCatalog, data))


class AsyncPlansResource(AsyncAPIResource):
    """Prices of Teleleo: the subscriptions of the cabinet and the products of the store. Public, without a key."""

    async def get_catalog(
        self,
        *,
        currency: Union[Literal["GBP", "EUR"], NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> PlanCatalog:
        """
        List plans and prices.

        The prices of Teleleo and what each plan or product includes, in one currency: the subscriptions of
        the cabinet (monthly and yearly, paid per modem) and the products of the store (the modem alone and
        the modem with months of subscription). Public, the one operation without a key: no auth-key is
        needed, but a key sent with it must be valid, or the answer is 401. A subscription costs what the
        cabinet charges for it; a product costs what the store asks in that currency, with the store page in
        url. The answer is cached for 5 minutes, so a new price shows within 5 minutes. When the prices cannot
        be read, the last good answer is served for up to 24 hours (updated_at tells how old it is); with
        none, 503 PLAN_CATALOG_UNAVAILABLE.

        Args:
          currency: The currency of the prices. Any other value answers 400 PLAN_CURRENCY_NOT_SUPPORTED.

        Error codes (``error_message``): PLAN_CURRENCY_NOT_SUPPORTED, PLAN_CATALOG_UNAVAILABLE.

        Needs no API key: a client created without one can call it. A key the client has is sent, and the API
        answers 401 (``AuthenticationError``) when that key is not valid.
        """
        data = await self._client._request(
            "GET",
            "/plan",
            query={"currency": currency},
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
            requires_key=False,
        )
        return cast(PlanCatalog, construct_type(PlanCatalog, data))
