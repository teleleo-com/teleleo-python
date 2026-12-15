# File generated from spec/openapi.yaml by scripts/generate.py. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Union, cast

from typing_extensions import Literal

from .._models import construct_type
from .._resource import AsyncAPIResource, SyncAPIResource
from .._types import NOT_GIVEN, Headers, NotGiven, Query, Timeout
from ..types import Pricing

__all__ = ["PricingResource", "AsyncPricingResource"]


class PricingResource(SyncAPIResource):
    """
    Prices and texts of a Teleleo site: the subscriptions, the products and the features, in the language of
    the site. Public, without a key.
    """

    def get(
        self,
        *,
        site: Union[Literal["main", "corp", "ai", "it"], NotGiven] = NOT_GIVEN,
        lang: Union[Literal["en", "es", "fr", "zh-CN"], NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> Pricing:
        """
        Prices and texts of a Teleleo site.

        What a Teleleo site shows next to its prices, in one request: the subscriptions of the cabinet
        (monthly and yearly, paid per modem) and the products of the store (the modem alone, the modem with
        months of subscription and the modem with a lifetime subscription), each with its prices in every
        currency it has one in, and the features the site lists, all named in the language asked for. Look a
        subscription and a product up by id: keys that never change. The subscriptions and products, their
        order, prices, url and is_available are the same for every site and lang, which change only the texts.
        A text without a translation into lang is answered in English. Public, without a key: no auth-key is
        needed, but a key sent with it must be valid, or the answer is 401; a cache that keeps an answer
        (Cache-Control) may serve it without checking the key. The prices and texts are kept for 5 minutes;
        the first request after that is still answered with them while they are read again, and an answer may
        be kept for a minute more (Cache-Control). When Shopify cannot be read, the last good prices and texts
        are served for up to 24 hours. Texts of lang that cannot be read are answered in English; when no
        texts can be read at all, the subscriptions and products are named in English and features is empty.
        Only when there are no prices to serve the answer is 503 PRICING_UNAVAILABLE. A complete answer
        carries Cache-Control: public, max-age=60; one that stands in for a better answer (English instead of
        lang, no texts, or without the prices of a currency that cannot be read now) carries Cache-Control:
        no-store.

        Args:
          site: The Teleleo site the answer is for: it picks the features listed, in the order of that site. A
                site that lists no features answers an empty features list. Any other value answers 400
                PRICING_SITE_NOT_SUPPORTED. Defaults to ``main``.
          lang: The language of the names and the features: English, Spanish, French or simplified Chinese. A text
                without a translation is answered in English. Any other value (lower case only, zh-CN as
                written) answers 400 PRICING_LANGUAGE_NOT_SUPPORTED. Defaults to ``en``.

        Error codes (``error_message``): PRICING_SITE_NOT_SUPPORTED, PRICING_LANGUAGE_NOT_SUPPORTED,
        PRICING_UNAVAILABLE.

        Needs no API key: a client created without one can call it. A key the client has is sent, and the API
        answers 401 (``AuthenticationError``) when that key is not valid.
        """
        data = self._client._request(
            "GET",
            "/pricing",
            query={"site": site, "lang": lang},
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
            requires_key=False,
        )
        return cast(Pricing, construct_type(Pricing, data))


class AsyncPricingResource(AsyncAPIResource):
    """
    Prices and texts of a Teleleo site: the subscriptions, the products and the features, in the language of
    the site. Public, without a key.
    """

    async def get(
        self,
        *,
        site: Union[Literal["main", "corp", "ai", "it"], NotGiven] = NOT_GIVEN,
        lang: Union[Literal["en", "es", "fr", "zh-CN"], NotGiven] = NOT_GIVEN,
        extra_headers: Optional[Headers] = None,
        extra_query: Optional[Query] = None,
        timeout: Union[Timeout, NotGiven] = NOT_GIVEN,
    ) -> Pricing:
        """
        Prices and texts of a Teleleo site.

        What a Teleleo site shows next to its prices, in one request: the subscriptions of the cabinet
        (monthly and yearly, paid per modem) and the products of the store (the modem alone, the modem with
        months of subscription and the modem with a lifetime subscription), each with its prices in every
        currency it has one in, and the features the site lists, all named in the language asked for. Look a
        subscription and a product up by id: keys that never change. The subscriptions and products, their
        order, prices, url and is_available are the same for every site and lang, which change only the texts.
        A text without a translation into lang is answered in English. Public, without a key: no auth-key is
        needed, but a key sent with it must be valid, or the answer is 401; a cache that keeps an answer
        (Cache-Control) may serve it without checking the key. The prices and texts are kept for 5 minutes;
        the first request after that is still answered with them while they are read again, and an answer may
        be kept for a minute more (Cache-Control). When Shopify cannot be read, the last good prices and texts
        are served for up to 24 hours. Texts of lang that cannot be read are answered in English; when no
        texts can be read at all, the subscriptions and products are named in English and features is empty.
        Only when there are no prices to serve the answer is 503 PRICING_UNAVAILABLE. A complete answer
        carries Cache-Control: public, max-age=60; one that stands in for a better answer (English instead of
        lang, no texts, or without the prices of a currency that cannot be read now) carries Cache-Control:
        no-store.

        Args:
          site: The Teleleo site the answer is for: it picks the features listed, in the order of that site. A
                site that lists no features answers an empty features list. Any other value answers 400
                PRICING_SITE_NOT_SUPPORTED. Defaults to ``main``.
          lang: The language of the names and the features: English, Spanish, French or simplified Chinese. A text
                without a translation is answered in English. Any other value (lower case only, zh-CN as
                written) answers 400 PRICING_LANGUAGE_NOT_SUPPORTED. Defaults to ``en``.

        Error codes (``error_message``): PRICING_SITE_NOT_SUPPORTED, PRICING_LANGUAGE_NOT_SUPPORTED,
        PRICING_UNAVAILABLE.

        Needs no API key: a client created without one can call it. A key the client has is sent, and the API
        answers 401 (``AuthenticationError``) when that key is not valid.
        """
        data = await self._client._request(
            "GET",
            "/pricing",
            query={"site": site, "lang": lang},
            extra_headers=extra_headers,
            extra_query=extra_query,
            timeout=timeout,
            requires_key=False,
        )
        return cast(Pricing, construct_type(Pricing, data))
