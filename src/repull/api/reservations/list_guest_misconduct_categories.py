from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_guest_misconduct_categories_channel import ListGuestMisconductCategoriesChannel
from ...models.list_guest_misconduct_categories_response_200 import ListGuestMisconductCategoriesResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    channel: ListGuestMisconductCategoriesChannel | Unset = ListGuestMisconductCategoriesChannel.BOOKING,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_channel: str | Unset = UNSET
    if not isinstance(channel, Unset):
        json_channel = channel.value

    params["channel"] = json_channel


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/reservations/guest-misconduct-categories",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListGuestMisconductCategoriesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListGuestMisconductCategoriesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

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
    channel: ListGuestMisconductCategoriesChannel | Unset = ListGuestMisconductCategoriesChannel.BOOKING,

) -> Response[Error | ListGuestMisconductCategoriesResponse200]:
    r""" List guest misconduct categories

     Booking.com's guest misconduct categories, with their subcategories and the extra fields a category
    takes (the property-damage category takes `damage` on `POST /v1/reservations/{id}/guest-
    misconduct`). The list is Booking.com's and the same for every property; Repull reads it from
    Booking.com at most once a day (`fetchedAt`).

    `?channel=expedia`: Expedia's categories (Partner Central's \"Report this guest\" dialog) —
    `violated_policies`, `drug_activity`, `aggressive_behavior`, `damaged_property`, `fraud` — with no
    subcategories or extra fields, and `fetchedAt: null` (the list is fixed, not read live).

    Args:
        channel (ListGuestMisconductCategoriesChannel | Unset):  Default:
            ListGuestMisconductCategoriesChannel.BOOKING.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGuestMisconductCategoriesResponse200]
     """


    kwargs = _get_kwargs(
        channel=channel,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    channel: ListGuestMisconductCategoriesChannel | Unset = ListGuestMisconductCategoriesChannel.BOOKING,

) -> Error | ListGuestMisconductCategoriesResponse200 | None:
    r""" List guest misconduct categories

     Booking.com's guest misconduct categories, with their subcategories and the extra fields a category
    takes (the property-damage category takes `damage` on `POST /v1/reservations/{id}/guest-
    misconduct`). The list is Booking.com's and the same for every property; Repull reads it from
    Booking.com at most once a day (`fetchedAt`).

    `?channel=expedia`: Expedia's categories (Partner Central's \"Report this guest\" dialog) —
    `violated_policies`, `drug_activity`, `aggressive_behavior`, `damaged_property`, `fraud` — with no
    subcategories or extra fields, and `fetchedAt: null` (the list is fixed, not read live).

    Args:
        channel (ListGuestMisconductCategoriesChannel | Unset):  Default:
            ListGuestMisconductCategoriesChannel.BOOKING.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGuestMisconductCategoriesResponse200
     """


    return sync_detailed(
        client=client,
channel=channel,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    channel: ListGuestMisconductCategoriesChannel | Unset = ListGuestMisconductCategoriesChannel.BOOKING,

) -> Response[Error | ListGuestMisconductCategoriesResponse200]:
    r""" List guest misconduct categories

     Booking.com's guest misconduct categories, with their subcategories and the extra fields a category
    takes (the property-damage category takes `damage` on `POST /v1/reservations/{id}/guest-
    misconduct`). The list is Booking.com's and the same for every property; Repull reads it from
    Booking.com at most once a day (`fetchedAt`).

    `?channel=expedia`: Expedia's categories (Partner Central's \"Report this guest\" dialog) —
    `violated_policies`, `drug_activity`, `aggressive_behavior`, `damaged_property`, `fraud` — with no
    subcategories or extra fields, and `fetchedAt: null` (the list is fixed, not read live).

    Args:
        channel (ListGuestMisconductCategoriesChannel | Unset):  Default:
            ListGuestMisconductCategoriesChannel.BOOKING.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGuestMisconductCategoriesResponse200]
     """


    kwargs = _get_kwargs(
        channel=channel,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    channel: ListGuestMisconductCategoriesChannel | Unset = ListGuestMisconductCategoriesChannel.BOOKING,

) -> Error | ListGuestMisconductCategoriesResponse200 | None:
    r""" List guest misconduct categories

     Booking.com's guest misconduct categories, with their subcategories and the extra fields a category
    takes (the property-damage category takes `damage` on `POST /v1/reservations/{id}/guest-
    misconduct`). The list is Booking.com's and the same for every property; Repull reads it from
    Booking.com at most once a day (`fetchedAt`).

    `?channel=expedia`: Expedia's categories (Partner Central's \"Report this guest\" dialog) —
    `violated_policies`, `drug_activity`, `aggressive_behavior`, `damaged_property`, `fraud` — with no
    subcategories or extra fields, and `fetchedAt: null` (the list is fixed, not read live).

    Args:
        channel (ListGuestMisconductCategoriesChannel | Unset):  Default:
            ListGuestMisconductCategoriesChannel.BOOKING.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGuestMisconductCategoriesResponse200
     """


    return (await asyncio_detailed(
        client=client,
channel=channel,

    )).parsed
