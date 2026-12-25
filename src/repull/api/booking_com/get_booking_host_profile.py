from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_booking_host_profile_response_200 import GetBookingHostProfileResponse200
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
        "url": "/v1/channels/booking/properties/{id}/host-profile".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | GetBookingHostProfileResponse200 | None:
    if response.status_code == 200:
        response_200 = GetBookingHostProfileResponse200.from_dict(response.json())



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
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error | GetBookingHostProfileResponse200]:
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

) -> Response[Any | Error | GetBookingHostProfileResponse200]:
    r""" Get a Booking.com property's host profile

     Read the host profile Booking.com shows on the property page, live from Booking.com: the host or
    company name, whether it is a company, whether the host lives on site, the built / renovated /
    renting-since dates, the host photo or logo, the languages spoken, and the host messages per
    language.

    `messages` is keyed by message type, then by Booking.com language code: `aboutHost` (Booking.com's
    `owner_info`, \"about the host\" or \"about the company\"), `neighbourhood` (`neighborhood_info`),
    `welcome` (`welcome_message`) and `familyTips` (Booking.com family tips). The shape is the same as
    the `PUT` body, so a read can be edited and sent back.

    A property with no host profile yet answers with `profileExists: false` and empty fields, not an
    error.

    The trader (professional host) declaration is not part of any Booking.com connectivity API; it is
    set in the Booking.com Extranet.

    Refusals: `403 listing_inactive`, `422 not_available_on_extranet` (property connected through the
    Extranet login), `403 insufficient_access` (Booking.com refused Repull access to the property).

    Args:
        id (int):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetBookingHostProfileResponse200]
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

) -> Any | Error | GetBookingHostProfileResponse200 | None:
    r""" Get a Booking.com property's host profile

     Read the host profile Booking.com shows on the property page, live from Booking.com: the host or
    company name, whether it is a company, whether the host lives on site, the built / renovated /
    renting-since dates, the host photo or logo, the languages spoken, and the host messages per
    language.

    `messages` is keyed by message type, then by Booking.com language code: `aboutHost` (Booking.com's
    `owner_info`, \"about the host\" or \"about the company\"), `neighbourhood` (`neighborhood_info`),
    `welcome` (`welcome_message`) and `familyTips` (Booking.com family tips). The shape is the same as
    the `PUT` body, so a read can be edited and sent back.

    A property with no host profile yet answers with `profileExists: false` and empty fields, not an
    error.

    The trader (professional host) declaration is not part of any Booking.com connectivity API; it is
    set in the Booking.com Extranet.

    Refusals: `403 listing_inactive`, `422 not_available_on_extranet` (property connected through the
    Extranet login), `403 insufficient_access` (Booking.com refused Repull access to the property).

    Args:
        id (int):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetBookingHostProfileResponse200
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

) -> Response[Any | Error | GetBookingHostProfileResponse200]:
    r""" Get a Booking.com property's host profile

     Read the host profile Booking.com shows on the property page, live from Booking.com: the host or
    company name, whether it is a company, whether the host lives on site, the built / renovated /
    renting-since dates, the host photo or logo, the languages spoken, and the host messages per
    language.

    `messages` is keyed by message type, then by Booking.com language code: `aboutHost` (Booking.com's
    `owner_info`, \"about the host\" or \"about the company\"), `neighbourhood` (`neighborhood_info`),
    `welcome` (`welcome_message`) and `familyTips` (Booking.com family tips). The shape is the same as
    the `PUT` body, so a read can be edited and sent back.

    A property with no host profile yet answers with `profileExists: false` and empty fields, not an
    error.

    The trader (professional host) declaration is not part of any Booking.com connectivity API; it is
    set in the Booking.com Extranet.

    Refusals: `403 listing_inactive`, `422 not_available_on_extranet` (property connected through the
    Extranet login), `403 insufficient_access` (Booking.com refused Repull access to the property).

    Args:
        id (int):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetBookingHostProfileResponse200]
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

) -> Any | Error | GetBookingHostProfileResponse200 | None:
    r""" Get a Booking.com property's host profile

     Read the host profile Booking.com shows on the property page, live from Booking.com: the host or
    company name, whether it is a company, whether the host lives on site, the built / renovated /
    renting-since dates, the host photo or logo, the languages spoken, and the host messages per
    language.

    `messages` is keyed by message type, then by Booking.com language code: `aboutHost` (Booking.com's
    `owner_info`, \"about the host\" or \"about the company\"), `neighbourhood` (`neighborhood_info`),
    `welcome` (`welcome_message`) and `familyTips` (Booking.com family tips). The shape is the same as
    the `PUT` body, so a read can be edited and sent back.

    A property with no host profile yet answers with `profileExists: false` and empty fields, not an
    error.

    The trader (professional host) declaration is not part of any Booking.com connectivity API; it is
    set in the Booking.com Extranet.

    Refusals: `403 listing_inactive`, `422 not_available_on_extranet` (property connected through the
    Extranet login), `403 insufficient_access` (Booking.com refused Repull access to the property).

    Args:
        id (int):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetBookingHostProfileResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
hotel_id=hotel_id,

    )).parsed
