from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_vrbo_listing_rates_body import UpdateVrboListingRatesBody
from ...models.update_vrbo_listing_rates_response_200 import UpdateVrboListingRatesResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: UpdateVrboListingRatesBody,
    vrbo_listing_number: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["vrboListingNumber"] = vrbo_listing_number


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/vrbo/listings/{id}/rates".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateVrboListingRatesResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateVrboListingRatesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if response.status_code == 504:
        response_504 = Error.from_dict(response.json())



        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateVrboListingRatesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateVrboListingRatesBody,
    vrbo_listing_number: str | Unset = UNSET,

) -> Response[Error | UpdateVrboListingRatesResponse200]:
    r""" Update the Vrbo rates and stay discounts

     **Deprecated** — use `PUT /v1/listings/{id}/base-rates`, which does the same for every channel. This
    endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the [migration
    guide](https://repull.dev/docs/channel-endpoints-migration#vrbo-rates). It is removed only once no
    one calls it.

    Change the rates and stay discounts of the listing's existing Vrbo listing. **Partial:** send only
    the fields to change; a field you leave out is never changed on Vrbo, and a field sent as `null`
    means \"none\" (where the field can be cleared). Fields Vrbo can change but never empty once set are
    refused with `422 invalid_params` when sent empty or `null`, rather than answering OK while Vrbo
    keeps the old value. `startDate`, `endDate` (at most 3 years) and any of `nightlyRate` (one price),
    `nightlyRates` (`{sunday…saturday}`), `weeklyDiscountPercent`, `monthlyDiscountPercent` (0–99). A
    discount-only write keeps the current prices when each weekday has one price in the range; otherwise
    send `nightlyRates`. Nightly prices belong to the listing calendar (`PUT
    /v1/availability/{propertyId}`), whose push to Vrbo may put back a price set here; use this for the
    discounts and for prices on nights the calendar does not manage. While the listing's calendar push
    is writing, the answer is `409 vrbo_calendar_busy` with `retry_after` and nothing is changed.

    **Cost:** 1–2 calendar calls + 1 to read back (Vrbo's calendar quota, the one price pushes use) on
    Vrbo, spaced ~3 s apart per account. The answer comes once Vrbo has saved and the section has been
    read back.

    **When Vrbo refuses** a value the answer is `422 vrbo_rejected` with Vrbo's own message, the refused
    fields in `errors` and what Vrbo has now in `data`. A malformed body is `422 invalid_params` naming
    the field, and nothing is sent to Vrbo.

    Needs a Vrbo account connected with full access: one connected with messaging access answers `403
    vrbo_messaging_access`. Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        body (UpdateVrboListingRatesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateVrboListingRatesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
vrbo_listing_number=vrbo_listing_number,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateVrboListingRatesBody,
    vrbo_listing_number: str | Unset = UNSET,

) -> Error | UpdateVrboListingRatesResponse200 | None:
    r""" Update the Vrbo rates and stay discounts

     **Deprecated** — use `PUT /v1/listings/{id}/base-rates`, which does the same for every channel. This
    endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the [migration
    guide](https://repull.dev/docs/channel-endpoints-migration#vrbo-rates). It is removed only once no
    one calls it.

    Change the rates and stay discounts of the listing's existing Vrbo listing. **Partial:** send only
    the fields to change; a field you leave out is never changed on Vrbo, and a field sent as `null`
    means \"none\" (where the field can be cleared). Fields Vrbo can change but never empty once set are
    refused with `422 invalid_params` when sent empty or `null`, rather than answering OK while Vrbo
    keeps the old value. `startDate`, `endDate` (at most 3 years) and any of `nightlyRate` (one price),
    `nightlyRates` (`{sunday…saturday}`), `weeklyDiscountPercent`, `monthlyDiscountPercent` (0–99). A
    discount-only write keeps the current prices when each weekday has one price in the range; otherwise
    send `nightlyRates`. Nightly prices belong to the listing calendar (`PUT
    /v1/availability/{propertyId}`), whose push to Vrbo may put back a price set here; use this for the
    discounts and for prices on nights the calendar does not manage. While the listing's calendar push
    is writing, the answer is `409 vrbo_calendar_busy` with `retry_after` and nothing is changed.

    **Cost:** 1–2 calendar calls + 1 to read back (Vrbo's calendar quota, the one price pushes use) on
    Vrbo, spaced ~3 s apart per account. The answer comes once Vrbo has saved and the section has been
    read back.

    **When Vrbo refuses** a value the answer is `422 vrbo_rejected` with Vrbo's own message, the refused
    fields in `errors` and what Vrbo has now in `data`. A malformed body is `422 invalid_params` naming
    the field, and nothing is sent to Vrbo.

    Needs a Vrbo account connected with full access: one connected with messaging access answers `403
    vrbo_messaging_access`. Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        body (UpdateVrboListingRatesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateVrboListingRatesResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
vrbo_listing_number=vrbo_listing_number,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateVrboListingRatesBody,
    vrbo_listing_number: str | Unset = UNSET,

) -> Response[Error | UpdateVrboListingRatesResponse200]:
    r""" Update the Vrbo rates and stay discounts

     **Deprecated** — use `PUT /v1/listings/{id}/base-rates`, which does the same for every channel. This
    endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the [migration
    guide](https://repull.dev/docs/channel-endpoints-migration#vrbo-rates). It is removed only once no
    one calls it.

    Change the rates and stay discounts of the listing's existing Vrbo listing. **Partial:** send only
    the fields to change; a field you leave out is never changed on Vrbo, and a field sent as `null`
    means \"none\" (where the field can be cleared). Fields Vrbo can change but never empty once set are
    refused with `422 invalid_params` when sent empty or `null`, rather than answering OK while Vrbo
    keeps the old value. `startDate`, `endDate` (at most 3 years) and any of `nightlyRate` (one price),
    `nightlyRates` (`{sunday…saturday}`), `weeklyDiscountPercent`, `monthlyDiscountPercent` (0–99). A
    discount-only write keeps the current prices when each weekday has one price in the range; otherwise
    send `nightlyRates`. Nightly prices belong to the listing calendar (`PUT
    /v1/availability/{propertyId}`), whose push to Vrbo may put back a price set here; use this for the
    discounts and for prices on nights the calendar does not manage. While the listing's calendar push
    is writing, the answer is `409 vrbo_calendar_busy` with `retry_after` and nothing is changed.

    **Cost:** 1–2 calendar calls + 1 to read back (Vrbo's calendar quota, the one price pushes use) on
    Vrbo, spaced ~3 s apart per account. The answer comes once Vrbo has saved and the section has been
    read back.

    **When Vrbo refuses** a value the answer is `422 vrbo_rejected` with Vrbo's own message, the refused
    fields in `errors` and what Vrbo has now in `data`. A malformed body is `422 invalid_params` naming
    the field, and nothing is sent to Vrbo.

    Needs a Vrbo account connected with full access: one connected with messaging access answers `403
    vrbo_messaging_access`. Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        body (UpdateVrboListingRatesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateVrboListingRatesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
vrbo_listing_number=vrbo_listing_number,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateVrboListingRatesBody,
    vrbo_listing_number: str | Unset = UNSET,

) -> Error | UpdateVrboListingRatesResponse200 | None:
    r""" Update the Vrbo rates and stay discounts

     **Deprecated** — use `PUT /v1/listings/{id}/base-rates`, which does the same for every channel. This
    endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the [migration
    guide](https://repull.dev/docs/channel-endpoints-migration#vrbo-rates). It is removed only once no
    one calls it.

    Change the rates and stay discounts of the listing's existing Vrbo listing. **Partial:** send only
    the fields to change; a field you leave out is never changed on Vrbo, and a field sent as `null`
    means \"none\" (where the field can be cleared). Fields Vrbo can change but never empty once set are
    refused with `422 invalid_params` when sent empty or `null`, rather than answering OK while Vrbo
    keeps the old value. `startDate`, `endDate` (at most 3 years) and any of `nightlyRate` (one price),
    `nightlyRates` (`{sunday…saturday}`), `weeklyDiscountPercent`, `monthlyDiscountPercent` (0–99). A
    discount-only write keeps the current prices when each weekday has one price in the range; otherwise
    send `nightlyRates`. Nightly prices belong to the listing calendar (`PUT
    /v1/availability/{propertyId}`), whose push to Vrbo may put back a price set here; use this for the
    discounts and for prices on nights the calendar does not manage. While the listing's calendar push
    is writing, the answer is `409 vrbo_calendar_busy` with `retry_after` and nothing is changed.

    **Cost:** 1–2 calendar calls + 1 to read back (Vrbo's calendar quota, the one price pushes use) on
    Vrbo, spaced ~3 s apart per account. The answer comes once Vrbo has saved and the section has been
    read back.

    **When Vrbo refuses** a value the answer is `422 vrbo_rejected` with Vrbo's own message, the refused
    fields in `errors` and what Vrbo has now in `data`. A malformed body is `422 invalid_params` naming
    the field, and nothing is sent to Vrbo.

    Needs a Vrbo account connected with full access: one connected with messaging access answers `403
    vrbo_messaging_access`. Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        body (UpdateVrboListingRatesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateVrboListingRatesResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
vrbo_listing_number=vrbo_listing_number,

    )).parsed
