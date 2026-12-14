from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_guest_misconduct_categories_response_200 import ListGuestMisconductCategoriesResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/reservations/guest-misconduct-categories",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListGuestMisconductCategoriesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListGuestMisconductCategoriesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListGuestMisconductCategoriesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ListGuestMisconductCategoriesResponse200]:
    """ List guest misconduct categories

     Booking.com's guest misconduct categories, with their subcategories and the extra fields a category
    takes (the property-damage category takes `damage` on `POST /v1/reservations/{id}/guest-
    misconduct`). The list is Booking.com's and the same for every property; Repull reads it from
    Booking.com at most once a day (`fetchedAt`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGuestMisconductCategoriesResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,

) -> Error | ListGuestMisconductCategoriesResponse200 | None:
    """ List guest misconduct categories

     Booking.com's guest misconduct categories, with their subcategories and the extra fields a category
    takes (the property-damage category takes `damage` on `POST /v1/reservations/{id}/guest-
    misconduct`). The list is Booking.com's and the same for every property; Repull reads it from
    Booking.com at most once a day (`fetchedAt`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGuestMisconductCategoriesResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ListGuestMisconductCategoriesResponse200]:
    """ List guest misconduct categories

     Booking.com's guest misconduct categories, with their subcategories and the extra fields a category
    takes (the property-damage category takes `damage` on `POST /v1/reservations/{id}/guest-
    misconduct`). The list is Booking.com's and the same for every property; Repull reads it from
    Booking.com at most once a day (`fetchedAt`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGuestMisconductCategoriesResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,

) -> Error | ListGuestMisconductCategoriesResponse200 | None:
    """ List guest misconduct categories

     Booking.com's guest misconduct categories, with their subcategories and the extra fields a category
    takes (the property-damage category takes `damage` on `POST /v1/reservations/{id}/guest-
    misconduct`). The list is Booking.com's and the same for every property; Repull reads it from
    Booking.com at most once a day (`fetchedAt`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGuestMisconductCategoriesResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
