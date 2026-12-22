from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_listing_rate_plans_channel import ListListingRatePlansChannel
from ...models.list_listing_rate_plans_status import ListListingRatePlansStatus
from ...models.rate_plan_list_response import RatePlanListResponse
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    channel: ListListingRatePlansChannel | Unset = UNSET,
    status: ListListingRatePlansStatus | Unset = ListListingRatePlansStatus.ACTIVE,
    property_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_channel: str | Unset = UNSET
    if not isinstance(channel, Unset):
        json_channel = channel.value

    params["channel"] = json_channel

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["propertyId"] = property_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}/rate-plans".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RatePlanListResponse | None:
    if response.status_code == 200:
        response_200 = RatePlanListResponse.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RatePlanListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    channel: ListListingRatePlansChannel | Unset = UNSET,
    status: ListListingRatePlansStatus | Unset = ListListingRatePlansStatus.ACTIVE,
    property_id: str | Unset = UNSET,

) -> Response[Error | RatePlanListResponse]:
    """ List a listing's rate plans

     The Booking.com and Expedia rate plans of the listing, in one model. A Booking.com plan belongs to
    the property (`scope: property`) and is sold on the rooms in `rooms`; `isCalendarPlan` marks the
    plan the listing calendar prices. Derived plans follow their parent's price; standalone plans other
    than the calendar plan are priced with `PUT /v1/channels/booking/availability` (`rateId` =
    `channelRatePlanId`).

    The id (`booking:70596571`) is the value reservations carry in `financials.ratePlan.id`.

    Airbnb and Vrbo have no rate plans: `channel=airbnb` or `channel=vrbo` is `422
    rate_plans_not_supported`.

    Args:
        id (int):
        channel (ListListingRatePlansChannel | Unset):
        status (ListListingRatePlansStatus | Unset):  Default: ListListingRatePlansStatus.ACTIVE.
        property_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RatePlanListResponse]
     """


    kwargs = _get_kwargs(
        id=id,
channel=channel,
status=status,
property_id=property_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    channel: ListListingRatePlansChannel | Unset = UNSET,
    status: ListListingRatePlansStatus | Unset = ListListingRatePlansStatus.ACTIVE,
    property_id: str | Unset = UNSET,

) -> Error | RatePlanListResponse | None:
    """ List a listing's rate plans

     The Booking.com and Expedia rate plans of the listing, in one model. A Booking.com plan belongs to
    the property (`scope: property`) and is sold on the rooms in `rooms`; `isCalendarPlan` marks the
    plan the listing calendar prices. Derived plans follow their parent's price; standalone plans other
    than the calendar plan are priced with `PUT /v1/channels/booking/availability` (`rateId` =
    `channelRatePlanId`).

    The id (`booking:70596571`) is the value reservations carry in `financials.ratePlan.id`.

    Airbnb and Vrbo have no rate plans: `channel=airbnb` or `channel=vrbo` is `422
    rate_plans_not_supported`.

    Args:
        id (int):
        channel (ListListingRatePlansChannel | Unset):
        status (ListListingRatePlansStatus | Unset):  Default: ListListingRatePlansStatus.ACTIVE.
        property_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RatePlanListResponse
     """


    return sync_detailed(
        id=id,
client=client,
channel=channel,
status=status,
property_id=property_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    channel: ListListingRatePlansChannel | Unset = UNSET,
    status: ListListingRatePlansStatus | Unset = ListListingRatePlansStatus.ACTIVE,
    property_id: str | Unset = UNSET,

) -> Response[Error | RatePlanListResponse]:
    """ List a listing's rate plans

     The Booking.com and Expedia rate plans of the listing, in one model. A Booking.com plan belongs to
    the property (`scope: property`) and is sold on the rooms in `rooms`; `isCalendarPlan` marks the
    plan the listing calendar prices. Derived plans follow their parent's price; standalone plans other
    than the calendar plan are priced with `PUT /v1/channels/booking/availability` (`rateId` =
    `channelRatePlanId`).

    The id (`booking:70596571`) is the value reservations carry in `financials.ratePlan.id`.

    Airbnb and Vrbo have no rate plans: `channel=airbnb` or `channel=vrbo` is `422
    rate_plans_not_supported`.

    Args:
        id (int):
        channel (ListListingRatePlansChannel | Unset):
        status (ListListingRatePlansStatus | Unset):  Default: ListListingRatePlansStatus.ACTIVE.
        property_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RatePlanListResponse]
     """


    kwargs = _get_kwargs(
        id=id,
channel=channel,
status=status,
property_id=property_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    channel: ListListingRatePlansChannel | Unset = UNSET,
    status: ListListingRatePlansStatus | Unset = ListListingRatePlansStatus.ACTIVE,
    property_id: str | Unset = UNSET,

) -> Error | RatePlanListResponse | None:
    """ List a listing's rate plans

     The Booking.com and Expedia rate plans of the listing, in one model. A Booking.com plan belongs to
    the property (`scope: property`) and is sold on the rooms in `rooms`; `isCalendarPlan` marks the
    plan the listing calendar prices. Derived plans follow their parent's price; standalone plans other
    than the calendar plan are priced with `PUT /v1/channels/booking/availability` (`rateId` =
    `channelRatePlanId`).

    The id (`booking:70596571`) is the value reservations carry in `financials.ratePlan.id`.

    Airbnb and Vrbo have no rate plans: `channel=airbnb` or `channel=vrbo` is `422
    rate_plans_not_supported`.

    Args:
        id (int):
        channel (ListListingRatePlansChannel | Unset):
        status (ListListingRatePlansStatus | Unset):  Default: ListListingRatePlansStatus.ACTIVE.
        property_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RatePlanListResponse
     """


    return (await asyncio_detailed(
        id=id,
client=client,
channel=channel,
status=status,
property_id=property_id,

    )).parsed
