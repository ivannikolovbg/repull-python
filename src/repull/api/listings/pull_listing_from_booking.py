from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.pull_listing_from_booking_body import PullListingFromBookingBody
from ...models.pull_listing_from_booking_response_200 import PullListingFromBookingResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: PullListingFromBookingBody | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/listings/{id}/pull/booking".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PullListingFromBookingResponse200 | None:
    if response.status_code == 200:
        response_200 = PullListingFromBookingResponse200.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PullListingFromBookingResponse200]:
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
    body: PullListingFromBookingBody | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> Response[Error | PullListingFromBookingResponse200]:
    """ Refresh a listing from Booking.com

     Re-read this listing's Booking.com property from Booking.com and update your stored copy, then
    report what was refreshed and when — the Booking.com counterpart of `POST
    /v1/listings/{id}/pull/airbnb` and `/pull/vrbo`. Use it after the host changed something on
    Booking.com, or after a publish, to see what Booking.com kept.

    **Official Booking.com connection only.** The property is read through Booking.com's official APIs.
    A property connected through the Booking.com Extranet login answers `422 not_available_on_extranet`.

    **What it refreshes:** the property details (property type, rooms, capacity, check-in and check-out
    times), descriptions, photos, rooms and beds, and policies (children, smoking, pets, damage
    deposit). After it returns, those values are what `GET /v1/listings/{id}?include=content,details`
    serves. Booking.com facilities are kept on the Booking.com copy only (`GET
    /v1/channels/booking/content?type=facilities`). A read never changes the property on Booking.com.

    **What it does NOT refresh:** the calendar (rates and availability), reservations, messages, reviews
    or payouts. Those arrive through the channel's own sync.

    **Which property:** a listing mapped under several Booking.com properties needs `hotelId` (body) or
    `?hotel_id=`; without it the call answers `409 ambiguous_booking_mapping` with the ids to choose
    from.

    **Runs synchronously** — the response is the result, not a job id. Expect around 30 seconds.

    `refreshedFromChannel: false` means Booking.com did not answer this time and your stored copy was
    used; `refreshError` gives the reason.

    **One pull per listing per 15 minutes.** A second call inside the window returns `429
    rate_limit_exceeded` with `Retry-After` and `nextPullAvailableAt`, and makes no Booking.com calls.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (PullListingFromBookingBody | Unset): Optional. Omit the body to pull the listing's
            Booking.com property.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PullListingFromBookingResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
hotel_id=hotel_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PullListingFromBookingBody | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> Error | PullListingFromBookingResponse200 | None:
    """ Refresh a listing from Booking.com

     Re-read this listing's Booking.com property from Booking.com and update your stored copy, then
    report what was refreshed and when — the Booking.com counterpart of `POST
    /v1/listings/{id}/pull/airbnb` and `/pull/vrbo`. Use it after the host changed something on
    Booking.com, or after a publish, to see what Booking.com kept.

    **Official Booking.com connection only.** The property is read through Booking.com's official APIs.
    A property connected through the Booking.com Extranet login answers `422 not_available_on_extranet`.

    **What it refreshes:** the property details (property type, rooms, capacity, check-in and check-out
    times), descriptions, photos, rooms and beds, and policies (children, smoking, pets, damage
    deposit). After it returns, those values are what `GET /v1/listings/{id}?include=content,details`
    serves. Booking.com facilities are kept on the Booking.com copy only (`GET
    /v1/channels/booking/content?type=facilities`). A read never changes the property on Booking.com.

    **What it does NOT refresh:** the calendar (rates and availability), reservations, messages, reviews
    or payouts. Those arrive through the channel's own sync.

    **Which property:** a listing mapped under several Booking.com properties needs `hotelId` (body) or
    `?hotel_id=`; without it the call answers `409 ambiguous_booking_mapping` with the ids to choose
    from.

    **Runs synchronously** — the response is the result, not a job id. Expect around 30 seconds.

    `refreshedFromChannel: false` means Booking.com did not answer this time and your stored copy was
    used; `refreshError` gives the reason.

    **One pull per listing per 15 minutes.** A second call inside the window returns `429
    rate_limit_exceeded` with `Retry-After` and `nextPullAvailableAt`, and makes no Booking.com calls.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (PullListingFromBookingBody | Unset): Optional. Omit the body to pull the listing's
            Booking.com property.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PullListingFromBookingResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PullListingFromBookingBody | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> Response[Error | PullListingFromBookingResponse200]:
    """ Refresh a listing from Booking.com

     Re-read this listing's Booking.com property from Booking.com and update your stored copy, then
    report what was refreshed and when — the Booking.com counterpart of `POST
    /v1/listings/{id}/pull/airbnb` and `/pull/vrbo`. Use it after the host changed something on
    Booking.com, or after a publish, to see what Booking.com kept.

    **Official Booking.com connection only.** The property is read through Booking.com's official APIs.
    A property connected through the Booking.com Extranet login answers `422 not_available_on_extranet`.

    **What it refreshes:** the property details (property type, rooms, capacity, check-in and check-out
    times), descriptions, photos, rooms and beds, and policies (children, smoking, pets, damage
    deposit). After it returns, those values are what `GET /v1/listings/{id}?include=content,details`
    serves. Booking.com facilities are kept on the Booking.com copy only (`GET
    /v1/channels/booking/content?type=facilities`). A read never changes the property on Booking.com.

    **What it does NOT refresh:** the calendar (rates and availability), reservations, messages, reviews
    or payouts. Those arrive through the channel's own sync.

    **Which property:** a listing mapped under several Booking.com properties needs `hotelId` (body) or
    `?hotel_id=`; without it the call answers `409 ambiguous_booking_mapping` with the ids to choose
    from.

    **Runs synchronously** — the response is the result, not a job id. Expect around 30 seconds.

    `refreshedFromChannel: false` means Booking.com did not answer this time and your stored copy was
    used; `refreshError` gives the reason.

    **One pull per listing per 15 minutes.** A second call inside the window returns `429
    rate_limit_exceeded` with `Retry-After` and `nextPullAvailableAt`, and makes no Booking.com calls.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (PullListingFromBookingBody | Unset): Optional. Omit the body to pull the listing's
            Booking.com property.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PullListingFromBookingResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
hotel_id=hotel_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PullListingFromBookingBody | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> Error | PullListingFromBookingResponse200 | None:
    """ Refresh a listing from Booking.com

     Re-read this listing's Booking.com property from Booking.com and update your stored copy, then
    report what was refreshed and when — the Booking.com counterpart of `POST
    /v1/listings/{id}/pull/airbnb` and `/pull/vrbo`. Use it after the host changed something on
    Booking.com, or after a publish, to see what Booking.com kept.

    **Official Booking.com connection only.** The property is read through Booking.com's official APIs.
    A property connected through the Booking.com Extranet login answers `422 not_available_on_extranet`.

    **What it refreshes:** the property details (property type, rooms, capacity, check-in and check-out
    times), descriptions, photos, rooms and beds, and policies (children, smoking, pets, damage
    deposit). After it returns, those values are what `GET /v1/listings/{id}?include=content,details`
    serves. Booking.com facilities are kept on the Booking.com copy only (`GET
    /v1/channels/booking/content?type=facilities`). A read never changes the property on Booking.com.

    **What it does NOT refresh:** the calendar (rates and availability), reservations, messages, reviews
    or payouts. Those arrive through the channel's own sync.

    **Which property:** a listing mapped under several Booking.com properties needs `hotelId` (body) or
    `?hotel_id=`; without it the call answers `409 ambiguous_booking_mapping` with the ids to choose
    from.

    **Runs synchronously** — the response is the result, not a job id. Expect around 30 seconds.

    `refreshedFromChannel: false` means Booking.com did not answer this time and your stored copy was
    used; `refreshError` gives the reason.

    **One pull per listing per 15 minutes.** A second call inside the window returns `429
    rate_limit_exceeded` with `Retry-After` and `nextPullAvailableAt`, and makes no Booking.com calls.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (PullListingFromBookingBody | Unset): Optional. Omit the body to pull the listing's
            Booking.com property.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PullListingFromBookingResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    )).parsed
