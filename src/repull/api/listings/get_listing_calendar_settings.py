from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_listing_calendar_settings_response_200 import GetListingCalendarSettingsResponse200
from typing import cast



def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}/calendar-settings".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetListingCalendarSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetListingCalendarSettingsResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetListingCalendarSettingsResponse200]:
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

) -> Response[Error | GetListingCalendarSettingsResponse200]:
    """ Get a listing's calendar settings

     The rules every date of the listing follows unless the date sets its own: default minimum and
    maximum stay, advance notice, booking window, preparation time, the weekdays a stay may start or end
    on, and minimum stay by weekday. These are Airbnb's per-listing rules, read from Repull's stored
    copy (refreshed by the Airbnb sync and by every `PATCH`). Replaces `GET
    /v1/channels/airbnb/listings/{id}/availability` without dates (`rules`).

    A listing that is not on Airbnb returns `422 channel_not_supported`. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingCalendarSettingsResponse200]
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

) -> Error | GetListingCalendarSettingsResponse200 | None:
    """ Get a listing's calendar settings

     The rules every date of the listing follows unless the date sets its own: default minimum and
    maximum stay, advance notice, booking window, preparation time, the weekdays a stay may start or end
    on, and minimum stay by weekday. These are Airbnb's per-listing rules, read from Repull's stored
    copy (refreshed by the Airbnb sync and by every `PATCH`). Replaces `GET
    /v1/channels/airbnb/listings/{id}/availability` without dates (`rules`).

    A listing that is not on Airbnb returns `422 channel_not_supported`. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingCalendarSettingsResponse200
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetListingCalendarSettingsResponse200]:
    """ Get a listing's calendar settings

     The rules every date of the listing follows unless the date sets its own: default minimum and
    maximum stay, advance notice, booking window, preparation time, the weekdays a stay may start or end
    on, and minimum stay by weekday. These are Airbnb's per-listing rules, read from Repull's stored
    copy (refreshed by the Airbnb sync and by every `PATCH`). Replaces `GET
    /v1/channels/airbnb/listings/{id}/availability` without dates (`rules`).

    A listing that is not on Airbnb returns `422 channel_not_supported`. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingCalendarSettingsResponse200]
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

) -> Error | GetListingCalendarSettingsResponse200 | None:
    """ Get a listing's calendar settings

     The rules every date of the listing follows unless the date sets its own: default minimum and
    maximum stay, advance notice, booking window, preparation time, the weekdays a stay may start or end
    on, and minimum stay by weekday. These are Airbnb's per-listing rules, read from Repull's stored
    copy (refreshed by the Airbnb sync and by every `PATCH`). Replaces `GET
    /v1/channels/airbnb/listings/{id}/availability` without dates (`rules`).

    A listing that is not on Airbnb returns `422 channel_not_supported`. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingCalendarSettingsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
