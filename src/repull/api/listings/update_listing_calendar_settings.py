from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_listing_calendar_settings_body import UpdateListingCalendarSettingsBody
from ...models.update_listing_calendar_settings_response_200 import UpdateListingCalendarSettingsResponse200
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UpdateListingCalendarSettingsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/listings/{id}/calendar-settings".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateListingCalendarSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateListingCalendarSettingsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateListingCalendarSettingsResponse200]:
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
    body: UpdateListingCalendarSettingsBody,

) -> Response[Error | UpdateListingCalendarSettingsResponse200]:
    r""" Update a listing's calendar settings

     Changes the listing's calendar settings on Airbnb. Airbnb replaces the whole rules document on every
    change, so what you send is merged onto what Airbnb holds now — sending only `defaultMinNights`
    leaves the booking window, advance notice and the rest as they are. The answer is the settings
    Airbnb holds after the change, read back from Airbnb. Replaces `PUT
    /v1/channels/airbnb/listings/{id}/availability` with `type: \"rules\"`.

    A listing that is not on Airbnb returns `422 channel_not_supported`; a listing Airbnb does not let
    Repull write (API sync not switched on for it) returns `403 listing_not_api_connected`. Airbnb's
    refusals come back with Airbnb's reason.

    Args:
        id (int):
        body (UpdateListingCalendarSettingsBody): A partial change: a setting you do not send
            keeps the value Airbnb holds. Unknown fields are refused with `422`. Example:
            {'defaultMinNights': 2, 'advanceNoticeHours': 24, 'bookingWindowDays': 365}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateListingCalendarSettingsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateListingCalendarSettingsBody,

) -> Error | UpdateListingCalendarSettingsResponse200 | None:
    r""" Update a listing's calendar settings

     Changes the listing's calendar settings on Airbnb. Airbnb replaces the whole rules document on every
    change, so what you send is merged onto what Airbnb holds now — sending only `defaultMinNights`
    leaves the booking window, advance notice and the rest as they are. The answer is the settings
    Airbnb holds after the change, read back from Airbnb. Replaces `PUT
    /v1/channels/airbnb/listings/{id}/availability` with `type: \"rules\"`.

    A listing that is not on Airbnb returns `422 channel_not_supported`; a listing Airbnb does not let
    Repull write (API sync not switched on for it) returns `403 listing_not_api_connected`. Airbnb's
    refusals come back with Airbnb's reason.

    Args:
        id (int):
        body (UpdateListingCalendarSettingsBody): A partial change: a setting you do not send
            keeps the value Airbnb holds. Unknown fields are refused with `422`. Example:
            {'defaultMinNights': 2, 'advanceNoticeHours': 24, 'bookingWindowDays': 365}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateListingCalendarSettingsResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateListingCalendarSettingsBody,

) -> Response[Error | UpdateListingCalendarSettingsResponse200]:
    r""" Update a listing's calendar settings

     Changes the listing's calendar settings on Airbnb. Airbnb replaces the whole rules document on every
    change, so what you send is merged onto what Airbnb holds now — sending only `defaultMinNights`
    leaves the booking window, advance notice and the rest as they are. The answer is the settings
    Airbnb holds after the change, read back from Airbnb. Replaces `PUT
    /v1/channels/airbnb/listings/{id}/availability` with `type: \"rules\"`.

    A listing that is not on Airbnb returns `422 channel_not_supported`; a listing Airbnb does not let
    Repull write (API sync not switched on for it) returns `403 listing_not_api_connected`. Airbnb's
    refusals come back with Airbnb's reason.

    Args:
        id (int):
        body (UpdateListingCalendarSettingsBody): A partial change: a setting you do not send
            keeps the value Airbnb holds. Unknown fields are refused with `422`. Example:
            {'defaultMinNights': 2, 'advanceNoticeHours': 24, 'bookingWindowDays': 365}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateListingCalendarSettingsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateListingCalendarSettingsBody,

) -> Error | UpdateListingCalendarSettingsResponse200 | None:
    r""" Update a listing's calendar settings

     Changes the listing's calendar settings on Airbnb. Airbnb replaces the whole rules document on every
    change, so what you send is merged onto what Airbnb holds now — sending only `defaultMinNights`
    leaves the booking window, advance notice and the rest as they are. The answer is the settings
    Airbnb holds after the change, read back from Airbnb. Replaces `PUT
    /v1/channels/airbnb/listings/{id}/availability` with `type: \"rules\"`.

    A listing that is not on Airbnb returns `422 channel_not_supported`; a listing Airbnb does not let
    Repull write (API sync not switched on for it) returns `403 listing_not_api_connected`. Airbnb's
    refusals come back with Airbnb's reason.

    Args:
        id (int):
        body (UpdateListingCalendarSettingsBody): A partial change: a setting you do not send
            keeps the value Airbnb holds. Unknown fields are refused with `422`. Example:
            {'defaultMinNights': 2, 'advanceNoticeHours': 24, 'bookingWindowDays': 365}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateListingCalendarSettingsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
