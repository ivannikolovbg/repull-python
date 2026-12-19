from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_listing_base_rates_body import UpdateListingBaseRatesBody
from ...models.update_listing_base_rates_channel import UpdateListingBaseRatesChannel
from ...models.update_listing_base_rates_response_200 import UpdateListingBaseRatesResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: UpdateListingBaseRatesBody,
    vrbo_listing_number: str | Unset = UNSET,
    channel: UpdateListingBaseRatesChannel | Unset = UpdateListingBaseRatesChannel.VRBO,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["vrboListingNumber"] = vrbo_listing_number

    json_channel: str | Unset = UNSET
    if not isinstance(channel, Unset):
        json_channel = channel.value

    params["channel"] = json_channel


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/listings/{id}/base-rates".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateListingBaseRatesResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateListingBaseRatesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateListingBaseRatesResponse200]:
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
    body: UpdateListingBaseRatesBody,
    vrbo_listing_number: str | Unset = UNSET,
    channel: UpdateListingBaseRatesChannel | Unset = UpdateListingBaseRatesChannel.VRBO,

) -> Response[Error | UpdateListingBaseRatesResponse200]:
    """ Set the listing's base rates (Vrbo)

     `startDate`, `endDate` (at most 3 years) and any of `nightlyRate` (one price), `weekdayPrices` (`{
    sunday … saturday }`; `nightlyRates` is accepted), `weeklyDiscountPercent`, `monthlyDiscountPercent`
    (0–99). Written to Vrbo and read back. Nightly prices for every channel belong to `PUT
    /v1/availability/{propertyId}`, whose push to Vrbo may put back a price set here; use base rates for
    the weekday prices, the stay discounts and nights the calendar does not manage. Same Vrbo calls and
    the same answer as `/v1/channels/vrbo/listings/{id}/rates`. While the listing's calendar push is
    writing, the answer is `409 vrbo_calendar_busy` with `retry_after` and nothing is changed.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        channel (UpdateListingBaseRatesChannel | Unset):  Default:
            UpdateListingBaseRatesChannel.VRBO.
        body (UpdateListingBaseRatesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateListingBaseRatesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
vrbo_listing_number=vrbo_listing_number,
channel=channel,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateListingBaseRatesBody,
    vrbo_listing_number: str | Unset = UNSET,
    channel: UpdateListingBaseRatesChannel | Unset = UpdateListingBaseRatesChannel.VRBO,

) -> Error | UpdateListingBaseRatesResponse200 | None:
    """ Set the listing's base rates (Vrbo)

     `startDate`, `endDate` (at most 3 years) and any of `nightlyRate` (one price), `weekdayPrices` (`{
    sunday … saturday }`; `nightlyRates` is accepted), `weeklyDiscountPercent`, `monthlyDiscountPercent`
    (0–99). Written to Vrbo and read back. Nightly prices for every channel belong to `PUT
    /v1/availability/{propertyId}`, whose push to Vrbo may put back a price set here; use base rates for
    the weekday prices, the stay discounts and nights the calendar does not manage. Same Vrbo calls and
    the same answer as `/v1/channels/vrbo/listings/{id}/rates`. While the listing's calendar push is
    writing, the answer is `409 vrbo_calendar_busy` with `retry_after` and nothing is changed.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        channel (UpdateListingBaseRatesChannel | Unset):  Default:
            UpdateListingBaseRatesChannel.VRBO.
        body (UpdateListingBaseRatesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateListingBaseRatesResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
vrbo_listing_number=vrbo_listing_number,
channel=channel,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateListingBaseRatesBody,
    vrbo_listing_number: str | Unset = UNSET,
    channel: UpdateListingBaseRatesChannel | Unset = UpdateListingBaseRatesChannel.VRBO,

) -> Response[Error | UpdateListingBaseRatesResponse200]:
    """ Set the listing's base rates (Vrbo)

     `startDate`, `endDate` (at most 3 years) and any of `nightlyRate` (one price), `weekdayPrices` (`{
    sunday … saturday }`; `nightlyRates` is accepted), `weeklyDiscountPercent`, `monthlyDiscountPercent`
    (0–99). Written to Vrbo and read back. Nightly prices for every channel belong to `PUT
    /v1/availability/{propertyId}`, whose push to Vrbo may put back a price set here; use base rates for
    the weekday prices, the stay discounts and nights the calendar does not manage. Same Vrbo calls and
    the same answer as `/v1/channels/vrbo/listings/{id}/rates`. While the listing's calendar push is
    writing, the answer is `409 vrbo_calendar_busy` with `retry_after` and nothing is changed.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        channel (UpdateListingBaseRatesChannel | Unset):  Default:
            UpdateListingBaseRatesChannel.VRBO.
        body (UpdateListingBaseRatesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateListingBaseRatesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
vrbo_listing_number=vrbo_listing_number,
channel=channel,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateListingBaseRatesBody,
    vrbo_listing_number: str | Unset = UNSET,
    channel: UpdateListingBaseRatesChannel | Unset = UpdateListingBaseRatesChannel.VRBO,

) -> Error | UpdateListingBaseRatesResponse200 | None:
    """ Set the listing's base rates (Vrbo)

     `startDate`, `endDate` (at most 3 years) and any of `nightlyRate` (one price), `weekdayPrices` (`{
    sunday … saturday }`; `nightlyRates` is accepted), `weeklyDiscountPercent`, `monthlyDiscountPercent`
    (0–99). Written to Vrbo and read back. Nightly prices for every channel belong to `PUT
    /v1/availability/{propertyId}`, whose push to Vrbo may put back a price set here; use base rates for
    the weekday prices, the stay discounts and nights the calendar does not manage. Same Vrbo calls and
    the same answer as `/v1/channels/vrbo/listings/{id}/rates`. While the listing's calendar push is
    writing, the answer is `409 vrbo_calendar_busy` with `retry_after` and nothing is changed.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        channel (UpdateListingBaseRatesChannel | Unset):  Default:
            UpdateListingBaseRatesChannel.VRBO.
        body (UpdateListingBaseRatesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateListingBaseRatesResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
vrbo_listing_number=vrbo_listing_number,
channel=channel,

    )).parsed
