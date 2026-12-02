# File generated from spec/openapi.yaml by scripts/generate.py. Do not edit by hand.

from __future__ import annotations

import warnings
from typing import Optional, Union, cast

from typing_extensions import Literal

from .._models import construct_type
from .._resource import AsyncAPIResource, SyncAPIResource
from .._types import NOT_GIVEN, Headers, NotGiven, Query, Timeout
from ..types import PlanCatalog

__all__ = ["PlansResource", "AsyncPlansResource"]


class PlansResource(SyncAPIResource):
    """
    Prices of Teleleo: the subscriptions of the cabinet and the products of the store. Public, without a key.
    Deprecated: use Pricing.
    """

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

        Deprecated since 1.5.0: use GET /pricing, which answers the same subscriptions and products with their
        prices in every currency, named in the language of a Teleleo site, with the features of the site.
        Removed in v2, not before 2027-03-10. The prices of Teleleo and what each plan or product includes:
        the subscriptions of the cabinet (monthly and yearly, paid per modem) and the products of the store
        (the modem alone, the modem with months of subscription and the modem with a lifetime subscription),
        each with its price in every currency it has one in (prices: GBP, then EUR), and the free trial of a
        new modem (trial). Look a subscription up by plan and a product by handle: keys that never change. The
        subscriptions and products, their order and their prices are the same whatever currency is asked for.
        Public, without a key, as GET /pricing: no auth-key is needed, but a key sent with it must be valid,
        or the answer is 401. A subscription costs what the cabinet charges for it; a product costs what the
        store asks in the market of that currency, with the store page in url. The deprecated currency
        parameter picks only the currency of the deprecated field price; read the price in the currency you
        need from prices instead. The answer is cached for 5 minutes, so a new price shows within 5 minutes.
        When the prices of a currency cannot be read, its last good prices are served for up to 24 hours
        (updated_at tells how old the oldest of them is). A currency with no prices of the last 24 hours is
        left out of prices and the answer still comes with what the other currency lists; only when no
        currency has prices to serve the answer is 503 PLAN_CATALOG_UNAVAILABLE.

        Args:
          currency: Deprecated since 1.4.0: read the price in the currency you need from prices, which carries
                every currency. The currency of the deprecated field price, and nothing else: the
                subscriptions, products and prices listed are the same for every value. Any other value
                answers 400 PLAN_CURRENCY_NOT_SUPPORTED. Defaults to ``GBP``.

        Error codes (``error_message``): PLAN_CURRENCY_NOT_SUPPORTED, PLAN_CATALOG_UNAVAILABLE.

        Needs no API key: a client created without one can call it. A key the client has is sent, and the API
        answers 401 (``AuthenticationError``) when that key is not valid.

        Deprecated: a call emits ``DeprecationWarning``. Use pricing.get(). GET /plan is removed in Teleleo
        API v2, not before 2027-03-10.
        """
        warnings.warn(
            "plans.get_catalog() is deprecated. Use pricing.get(). GET /plan is removed in Teleleo API v2, not before 2027-03-10.",
            DeprecationWarning,
            stacklevel=2,
        )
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
    """
    Prices of Teleleo: the subscriptions of the cabinet and the products of the store. Public, without a key.
    Deprecated: use Pricing.
    """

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

        Deprecated since 1.5.0: use GET /pricing, which answers the same subscriptions and products with their
        prices in every currency, named in the language of a Teleleo site, with the features of the site.
        Removed in v2, not before 2027-03-10. The prices of Teleleo and what each plan or product includes:
        the subscriptions of the cabinet (monthly and yearly, paid per modem) and the products of the store
        (the modem alone, the modem with months of subscription and the modem with a lifetime subscription),
        each with its price in every currency it has one in (prices: GBP, then EUR), and the free trial of a
        new modem (trial). Look a subscription up by plan and a product by handle: keys that never change. The
        subscriptions and products, their order and their prices are the same whatever currency is asked for.
        Public, without a key, as GET /pricing: no auth-key is needed, but a key sent with it must be valid,
        or the answer is 401. A subscription costs what the cabinet charges for it; a product costs what the
        store asks in the market of that currency, with the store page in url. The deprecated currency
        parameter picks only the currency of the deprecated field price; read the price in the currency you
        need from prices instead. The answer is cached for 5 minutes, so a new price shows within 5 minutes.
        When the prices of a currency cannot be read, its last good prices are served for up to 24 hours
        (updated_at tells how old the oldest of them is). A currency with no prices of the last 24 hours is
        left out of prices and the answer still comes with what the other currency lists; only when no
        currency has prices to serve the answer is 503 PLAN_CATALOG_UNAVAILABLE.

        Args:
          currency: Deprecated since 1.4.0: read the price in the currency you need from prices, which carries
                every currency. The currency of the deprecated field price, and nothing else: the
                subscriptions, products and prices listed are the same for every value. Any other value
                answers 400 PLAN_CURRENCY_NOT_SUPPORTED. Defaults to ``GBP``.

        Error codes (``error_message``): PLAN_CURRENCY_NOT_SUPPORTED, PLAN_CATALOG_UNAVAILABLE.

        Needs no API key: a client created without one can call it. A key the client has is sent, and the API
        answers 401 (``AuthenticationError``) when that key is not valid.

        Deprecated: a call emits ``DeprecationWarning``. Use pricing.get(). GET /plan is removed in Teleleo
        API v2, not before 2027-03-10.
        """
        warnings.warn(
            "plans.get_catalog() is deprecated. Use pricing.get(). GET /plan is removed in Teleleo API v2, not before 2027-03-10.",
            DeprecationWarning,
            stacklevel=2,
        )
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
