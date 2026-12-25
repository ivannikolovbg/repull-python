from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.airbnb_seamless_entry_response import AirbnbSeamlessEntryResponse
from ...models.error import Error
from typing import cast



def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/listings/{id}/seamless-entry".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AirbnbSeamlessEntryResponse | Any | Error | None:
    if response.status_code == 200:
        response_200 = AirbnbSeamlessEntryResponse.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AirbnbSeamlessEntryResponse | Any | Error]:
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

) -> Response[AirbnbSeamlessEntryResponse | Any | Error]:
    """ Get Airbnb Seamless Entry for a listing

     Airbnb Seamless Entry for one listing: whether it is on, its `status`, the lock Repull sends to
    Airbnb (`lockPreview`), the backup entry instruction, and `blockers` — anything that stops it from
    being turned on right now. Makes no call to Airbnb, and never returns a door code.

    With Seamless Entry on, Airbnb shows each guest their door code and how to use the lock in the
    Airbnb app; Repull sends each stay's access window to Airbnb (see
    `channelDetails.airbnb.seamlessEntry` on the reservation).

    **Airbnb must enable it first.** Airbnb enables Seamless Entry per partner app and per host. Until
    it has, every change answers `409 seamless_entry_not_enabled` and `status` stays `not_enabled` or
    `disabled` — nothing is sent to Airbnb.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-seamless-entry

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbSeamlessEntryResponse | Any | Error]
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

) -> AirbnbSeamlessEntryResponse | Any | Error | None:
    """ Get Airbnb Seamless Entry for a listing

     Airbnb Seamless Entry for one listing: whether it is on, its `status`, the lock Repull sends to
    Airbnb (`lockPreview`), the backup entry instruction, and `blockers` — anything that stops it from
    being turned on right now. Makes no call to Airbnb, and never returns a door code.

    With Seamless Entry on, Airbnb shows each guest their door code and how to use the lock in the
    Airbnb app; Repull sends each stay's access window to Airbnb (see
    `channelDetails.airbnb.seamlessEntry` on the reservation).

    **Airbnb must enable it first.** Airbnb enables Seamless Entry per partner app and per host. Until
    it has, every change answers `409 seamless_entry_not_enabled` and `status` stays `not_enabled` or
    `disabled` — nothing is sent to Airbnb.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-seamless-entry

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbSeamlessEntryResponse | Any | Error
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[AirbnbSeamlessEntryResponse | Any | Error]:
    """ Get Airbnb Seamless Entry for a listing

     Airbnb Seamless Entry for one listing: whether it is on, its `status`, the lock Repull sends to
    Airbnb (`lockPreview`), the backup entry instruction, and `blockers` — anything that stops it from
    being turned on right now. Makes no call to Airbnb, and never returns a door code.

    With Seamless Entry on, Airbnb shows each guest their door code and how to use the lock in the
    Airbnb app; Repull sends each stay's access window to Airbnb (see
    `channelDetails.airbnb.seamlessEntry` on the reservation).

    **Airbnb must enable it first.** Airbnb enables Seamless Entry per partner app and per host. Until
    it has, every change answers `409 seamless_entry_not_enabled` and `status` stays `not_enabled` or
    `disabled` — nothing is sent to Airbnb.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-seamless-entry

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbSeamlessEntryResponse | Any | Error]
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

) -> AirbnbSeamlessEntryResponse | Any | Error | None:
    """ Get Airbnb Seamless Entry for a listing

     Airbnb Seamless Entry for one listing: whether it is on, its `status`, the lock Repull sends to
    Airbnb (`lockPreview`), the backup entry instruction, and `blockers` — anything that stops it from
    being turned on right now. Makes no call to Airbnb, and never returns a door code.

    With Seamless Entry on, Airbnb shows each guest their door code and how to use the lock in the
    Airbnb app; Repull sends each stay's access window to Airbnb (see
    `channelDetails.airbnb.seamlessEntry` on the reservation).

    **Airbnb must enable it first.** Airbnb enables Seamless Entry per partner app and per host. Until
    it has, every change answers `409 seamless_entry_not_enabled` and `status` stays `not_enabled` or
    `disabled` — nothing is sent to Airbnb.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-seamless-entry

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbSeamlessEntryResponse | Any | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
