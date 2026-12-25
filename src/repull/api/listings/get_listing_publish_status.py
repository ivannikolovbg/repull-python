from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.listing_publish_status_response import ListingPublishStatusResponse
from typing import cast



def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}/publish-status".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListingPublishStatusResponse | None:
    if response.status_code == 200:
        response_200 = ListingPublishStatusResponse.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListingPublishStatusResponse]:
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

) -> Response[Error | ListingPublishStatusResponse]:
    r""" Per-channel publish status

     Returns connection state and sync activity per channel. `channels` is sync activity (empty until
    first push). `connections` is connection state (populated as soon as a channel is linked).
    Recommended polling cadence: at most once per 30s per listing — for bulk views, prefer `GET
    /v1/listings` and filter client-side.

    **When a push fails, this endpoint says why.** `channels[].pushError` carries the channel's own
    reason for the last failed push, verbatim — `\"Links and contact info can't be shared\"`, `\"Check-
    in start time must be before end time\"`, `\"property_type_group must be one of […]\"`. It is free
    text written by the channel, so render it next to the retry button rather than parsing it. `null`
    when the last push succeeded or none has run; pair it with `pushStatus` to tell those two apart.

    **It also says what you will not be allowed to change.** The `airbnb` entry in `connections` carries
    `lockedFields` — attributes Airbnb has locked on this listing. Airbnb does not refuse a write to
    one: it answers 200, reports the field as locked, and applies nothing, so a locked write is
    indistinguishable from a successful one unless you looked first. Read it before you let someone
    edit. Airbnb-only; no other channel has the concept, and no other entry carries the field.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListingPublishStatusResponse]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | ListingPublishStatusResponse | None:
    r""" Per-channel publish status

     Returns connection state and sync activity per channel. `channels` is sync activity (empty until
    first push). `connections` is connection state (populated as soon as a channel is linked).
    Recommended polling cadence: at most once per 30s per listing — for bulk views, prefer `GET
    /v1/listings` and filter client-side.

    **When a push fails, this endpoint says why.** `channels[].pushError` carries the channel's own
    reason for the last failed push, verbatim — `\"Links and contact info can't be shared\"`, `\"Check-
    in start time must be before end time\"`, `\"property_type_group must be one of […]\"`. It is free
    text written by the channel, so render it next to the retry button rather than parsing it. `null`
    when the last push succeeded or none has run; pair it with `pushStatus` to tell those two apart.

    **It also says what you will not be allowed to change.** The `airbnb` entry in `connections` carries
    `lockedFields` — attributes Airbnb has locked on this listing. Airbnb does not refuse a write to
    one: it answers 200, reports the field as locked, and applies nothing, so a locked write is
    indistinguishable from a successful one unless you looked first. Read it before you let someone
    edit. Airbnb-only; no other channel has the concept, and no other entry carries the field.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListingPublishStatusResponse
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ListingPublishStatusResponse]:
    r""" Per-channel publish status

     Returns connection state and sync activity per channel. `channels` is sync activity (empty until
    first push). `connections` is connection state (populated as soon as a channel is linked).
    Recommended polling cadence: at most once per 30s per listing — for bulk views, prefer `GET
    /v1/listings` and filter client-side.

    **When a push fails, this endpoint says why.** `channels[].pushError` carries the channel's own
    reason for the last failed push, verbatim — `\"Links and contact info can't be shared\"`, `\"Check-
    in start time must be before end time\"`, `\"property_type_group must be one of […]\"`. It is free
    text written by the channel, so render it next to the retry button rather than parsing it. `null`
    when the last push succeeded or none has run; pair it with `pushStatus` to tell those two apart.

    **It also says what you will not be allowed to change.** The `airbnb` entry in `connections` carries
    `lockedFields` — attributes Airbnb has locked on this listing. Airbnb does not refuse a write to
    one: it answers 200, reports the field as locked, and applies nothing, so a locked write is
    indistinguishable from a successful one unless you looked first. Read it before you let someone
    edit. Airbnb-only; no other channel has the concept, and no other entry carries the field.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListingPublishStatusResponse]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | ListingPublishStatusResponse | None:
    r""" Per-channel publish status

     Returns connection state and sync activity per channel. `channels` is sync activity (empty until
    first push). `connections` is connection state (populated as soon as a channel is linked).
    Recommended polling cadence: at most once per 30s per listing — for bulk views, prefer `GET
    /v1/listings` and filter client-side.

    **When a push fails, this endpoint says why.** `channels[].pushError` carries the channel's own
    reason for the last failed push, verbatim — `\"Links and contact info can't be shared\"`, `\"Check-
    in start time must be before end time\"`, `\"property_type_group must be one of […]\"`. It is free
    text written by the channel, so render it next to the retry button rather than parsing it. `null`
    when the last push succeeded or none has run; pair it with `pushStatus` to tell those two apart.

    **It also says what you will not be allowed to change.** The `airbnb` entry in `connections` carries
    `lockedFields` — attributes Airbnb has locked on this listing. Airbnb does not refuse a write to
    one: it answers 200, reports the field as locked, and applies nothing, so a locked write is
    indistinguishable from a successful one unless you looked first. Read it before you let someone
    edit. Airbnb-only; no other channel has the concept, and no other entry carries the field.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListingPublishStatusResponse
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
