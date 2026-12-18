from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.booking_host_profile_bulk_response import BookingHostProfileBulkResponse
from ...models.booking_host_profile_bulk_update import BookingHostProfileBulkUpdate
from ...models.error import Error
from typing import cast



def _get_kwargs(
    *,
    body: BookingHostProfileBulkUpdate,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/booking/host-profile",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BookingHostProfileBulkResponse | Error | None:
    if response.status_code == 200:
        response_200 = BookingHostProfileBulkResponse.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BookingHostProfileBulkResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BookingHostProfileBulkUpdate,

) -> Response[BookingHostProfileBulkResponse | Error]:
    """ Set the Booking.com host profile on many properties

     Apply one host profile to several Booking.com properties, or to all of them, in one call. The body
    takes the same fields as `PUT /v1/channels/booking/properties/{id}/host-profile` (left-out fields
    stay as they are), plus exactly one of:

    - `propertyIds`: Booking.com hotel ids (`hotelId` in `GET /v1/channels/booking/properties`);
    - `listingIds`: Repull listing ids, each resolved to its property;
    - `all: true`: every Booking.com property connected to this workspace.

    Booking.com takes host profiles one property at a time, so Repull works on the properties in
    parallel and answers once all are done, with one result per property: `applied` (with `changed`, the
    parts written; `[]` when the property already matched), `failed` (with `errors`, Booking.com's
    reasons and request ids, and `changed`, what did land) or `skipped` (under `all: true`, a property
    Repull cannot change through the API: one connected through the Extranet login, or one with an
    inactive listing; `reason` says which). A property you named that cannot be changed is `failed`, not
    `skipped`.

    The call is idempotent: running it again sends only what still differs, so it is safe to retry after
    a timeout or to rerun after fixing a failed property. `photoUrl` is downloaded once and uploaded to
    every property; a bad URL is refused (`422 photo_fetch_failed`) before any property is touched.
    Invalid fields are refused the same way.

    Args:
        body (BookingHostProfileBulkUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BookingHostProfileBulkResponse | Error]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BookingHostProfileBulkUpdate,

) -> BookingHostProfileBulkResponse | Error | None:
    """ Set the Booking.com host profile on many properties

     Apply one host profile to several Booking.com properties, or to all of them, in one call. The body
    takes the same fields as `PUT /v1/channels/booking/properties/{id}/host-profile` (left-out fields
    stay as they are), plus exactly one of:

    - `propertyIds`: Booking.com hotel ids (`hotelId` in `GET /v1/channels/booking/properties`);
    - `listingIds`: Repull listing ids, each resolved to its property;
    - `all: true`: every Booking.com property connected to this workspace.

    Booking.com takes host profiles one property at a time, so Repull works on the properties in
    parallel and answers once all are done, with one result per property: `applied` (with `changed`, the
    parts written; `[]` when the property already matched), `failed` (with `errors`, Booking.com's
    reasons and request ids, and `changed`, what did land) or `skipped` (under `all: true`, a property
    Repull cannot change through the API: one connected through the Extranet login, or one with an
    inactive listing; `reason` says which). A property you named that cannot be changed is `failed`, not
    `skipped`.

    The call is idempotent: running it again sends only what still differs, so it is safe to retry after
    a timeout or to rerun after fixing a failed property. `photoUrl` is downloaded once and uploaded to
    every property; a bad URL is refused (`422 photo_fetch_failed`) before any property is touched.
    Invalid fields are refused the same way.

    Args:
        body (BookingHostProfileBulkUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BookingHostProfileBulkResponse | Error
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BookingHostProfileBulkUpdate,

) -> Response[BookingHostProfileBulkResponse | Error]:
    """ Set the Booking.com host profile on many properties

     Apply one host profile to several Booking.com properties, or to all of them, in one call. The body
    takes the same fields as `PUT /v1/channels/booking/properties/{id}/host-profile` (left-out fields
    stay as they are), plus exactly one of:

    - `propertyIds`: Booking.com hotel ids (`hotelId` in `GET /v1/channels/booking/properties`);
    - `listingIds`: Repull listing ids, each resolved to its property;
    - `all: true`: every Booking.com property connected to this workspace.

    Booking.com takes host profiles one property at a time, so Repull works on the properties in
    parallel and answers once all are done, with one result per property: `applied` (with `changed`, the
    parts written; `[]` when the property already matched), `failed` (with `errors`, Booking.com's
    reasons and request ids, and `changed`, what did land) or `skipped` (under `all: true`, a property
    Repull cannot change through the API: one connected through the Extranet login, or one with an
    inactive listing; `reason` says which). A property you named that cannot be changed is `failed`, not
    `skipped`.

    The call is idempotent: running it again sends only what still differs, so it is safe to retry after
    a timeout or to rerun after fixing a failed property. `photoUrl` is downloaded once and uploaded to
    every property; a bad URL is refused (`422 photo_fetch_failed`) before any property is touched.
    Invalid fields are refused the same way.

    Args:
        body (BookingHostProfileBulkUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BookingHostProfileBulkResponse | Error]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BookingHostProfileBulkUpdate,

) -> BookingHostProfileBulkResponse | Error | None:
    """ Set the Booking.com host profile on many properties

     Apply one host profile to several Booking.com properties, or to all of them, in one call. The body
    takes the same fields as `PUT /v1/channels/booking/properties/{id}/host-profile` (left-out fields
    stay as they are), plus exactly one of:

    - `propertyIds`: Booking.com hotel ids (`hotelId` in `GET /v1/channels/booking/properties`);
    - `listingIds`: Repull listing ids, each resolved to its property;
    - `all: true`: every Booking.com property connected to this workspace.

    Booking.com takes host profiles one property at a time, so Repull works on the properties in
    parallel and answers once all are done, with one result per property: `applied` (with `changed`, the
    parts written; `[]` when the property already matched), `failed` (with `errors`, Booking.com's
    reasons and request ids, and `changed`, what did land) or `skipped` (under `all: true`, a property
    Repull cannot change through the API: one connected through the Extranet login, or one with an
    inactive listing; `reason` says which). A property you named that cannot be changed is `failed`, not
    `skipped`.

    The call is idempotent: running it again sends only what still differs, so it is safe to retry after
    a timeout or to rerun after fixing a failed property. `photoUrl` is downloaded once and uploaded to
    every property; a bad URL is refused (`422 photo_fetch_failed`) before any property is touched.
    Invalid fields are refused the same way.

    Args:
        body (BookingHostProfileBulkUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BookingHostProfileBulkResponse | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
