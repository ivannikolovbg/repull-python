from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_booking_listing_quality_response_200 import GetBookingListingQualityResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/booking/listings/{id}/quality".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetBookingListingQualityResponse200 | None:
    if response.status_code == 200:
        response_200 = GetBookingListingQualityResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetBookingListingQualityResponse200]:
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
    hotel_id: str | Unset = UNSET,

) -> Response[Error | GetBookingListingQualityResponse200]:
    """ Get Booking.com listing quality

     The quality of the listing's Booking.com property in the shape Expedia's quality uses — `score` /
    `outOf` (Booking.com's page score, with the area average), `nextSteps` (the page-score steps not
    done yet, then Booking.com's opportunities in its priority order) and `subscores` (page score,
    quality rating, review score and work-friendly score as percentages) — plus Booking.com's full
    Property Scores and Opportunities answers. Read live, read-only.

    When one of the two reads fails and the other answers, the answer is `200` with the failed part in
    `unavailable` and Booking.com's reason; when both fail it is the error (`403 insufficient_access`
    with Booking.com's reason, …) — never an empty answer.

    Args:
        id (int):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetBookingListingQualityResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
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
    hotel_id: str | Unset = UNSET,

) -> Error | GetBookingListingQualityResponse200 | None:
    """ Get Booking.com listing quality

     The quality of the listing's Booking.com property in the shape Expedia's quality uses — `score` /
    `outOf` (Booking.com's page score, with the area average), `nextSteps` (the page-score steps not
    done yet, then Booking.com's opportunities in its priority order) and `subscores` (page score,
    quality rating, review score and work-friendly score as percentages) — plus Booking.com's full
    Property Scores and Opportunities answers. Read live, read-only.

    When one of the two reads fails and the other answers, the answer is `200` with the failed part in
    `unavailable` and Booking.com's reason; when both fail it is the error (`403 insufficient_access`
    with Booking.com's reason, …) — never an empty answer.

    Args:
        id (int):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetBookingListingQualityResponse200
     """


    return sync_detailed(
        id=id,
client=client,
hotel_id=hotel_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    hotel_id: str | Unset = UNSET,

) -> Response[Error | GetBookingListingQualityResponse200]:
    """ Get Booking.com listing quality

     The quality of the listing's Booking.com property in the shape Expedia's quality uses — `score` /
    `outOf` (Booking.com's page score, with the area average), `nextSteps` (the page-score steps not
    done yet, then Booking.com's opportunities in its priority order) and `subscores` (page score,
    quality rating, review score and work-friendly score as percentages) — plus Booking.com's full
    Property Scores and Opportunities answers. Read live, read-only.

    When one of the two reads fails and the other answers, the answer is `200` with the failed part in
    `unavailable` and Booking.com's reason; when both fail it is the error (`403 insufficient_access`
    with Booking.com's reason, …) — never an empty answer.

    Args:
        id (int):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetBookingListingQualityResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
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
    hotel_id: str | Unset = UNSET,

) -> Error | GetBookingListingQualityResponse200 | None:
    """ Get Booking.com listing quality

     The quality of the listing's Booking.com property in the shape Expedia's quality uses — `score` /
    `outOf` (Booking.com's page score, with the area average), `nextSteps` (the page-score steps not
    done yet, then Booking.com's opportunities in its priority order) and `subscores` (page score,
    quality rating, review score and work-friendly score as percentages) — plus Booking.com's full
    Property Scores and Opportunities answers. Read live, read-only.

    When one of the two reads fails and the other answers, the answer is `200` with the failed part in
    `unavailable` and Booking.com's reason; when both fail it is the error (`403 insufficient_access`
    with Booking.com's reason, …) — never an empty answer.

    Args:
        id (int):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetBookingListingQualityResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
hotel_id=hotel_id,

    )).parsed
