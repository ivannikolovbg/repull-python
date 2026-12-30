from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_listing_settings_response_200 import GetListingSettingsResponse200
from typing import cast



def _get_kwargs(
    id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}/settings".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetListingSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetListingSettingsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetListingSettingsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetListingSettingsResponse200]:
    """ Get a listing's booking settings

     A listing's booking settings on every channel it is connected to: advance notice, booking window,
    Instant Book, preparation time, check-in, check-out and the same-day booking cut-off
    (`sameDayCutoff`).

    `settings` holds the listing's own values. `channels.<channel>` gives, per setting, the value the
    channel has (`value`), whether this endpoint can change it there (`supported`), and where it comes
    from (`source`): `listing` (the listing's own value), `channel` (a value set for that channel only)
    or `channel_default` (nothing set — the channel keeps its own, for example what was set in the
    Booking.com Extranet).

    Values are Repull's stored copies — Airbnb's synced settings, and the Booking.com advance booking
    window Repull sends — so the call is fast. Expedia's check-in, check-out and same-day booking cut-
    off are read from Partner Central (the property's) and kept for 10 minutes, so the first read of a
    property can take up to about 25 seconds; when Partner Central does not answer in time they read
    `null`. For Booking.com, `lastPushedAt` and `lastPushError` say whether the window reached every
    Booking.com room.

    Returns `403 listing_inactive` when the listing is inactive, `404` when it is not in this workspace.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingSettingsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetListingSettingsResponse200 | None:
    """ Get a listing's booking settings

     A listing's booking settings on every channel it is connected to: advance notice, booking window,
    Instant Book, preparation time, check-in, check-out and the same-day booking cut-off
    (`sameDayCutoff`).

    `settings` holds the listing's own values. `channels.<channel>` gives, per setting, the value the
    channel has (`value`), whether this endpoint can change it there (`supported`), and where it comes
    from (`source`): `listing` (the listing's own value), `channel` (a value set for that channel only)
    or `channel_default` (nothing set — the channel keeps its own, for example what was set in the
    Booking.com Extranet).

    Values are Repull's stored copies — Airbnb's synced settings, and the Booking.com advance booking
    window Repull sends — so the call is fast. Expedia's check-in, check-out and same-day booking cut-
    off are read from Partner Central (the property's) and kept for 10 minutes, so the first read of a
    property can take up to about 25 seconds; when Partner Central does not answer in time they read
    `null`. For Booking.com, `lastPushedAt` and `lastPushError` say whether the window reached every
    Booking.com room.

    Returns `403 listing_inactive` when the listing is inactive, `404` when it is not in this workspace.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingSettingsResponse200
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetListingSettingsResponse200]:
    """ Get a listing's booking settings

     A listing's booking settings on every channel it is connected to: advance notice, booking window,
    Instant Book, preparation time, check-in, check-out and the same-day booking cut-off
    (`sameDayCutoff`).

    `settings` holds the listing's own values. `channels.<channel>` gives, per setting, the value the
    channel has (`value`), whether this endpoint can change it there (`supported`), and where it comes
    from (`source`): `listing` (the listing's own value), `channel` (a value set for that channel only)
    or `channel_default` (nothing set — the channel keeps its own, for example what was set in the
    Booking.com Extranet).

    Values are Repull's stored copies — Airbnb's synced settings, and the Booking.com advance booking
    window Repull sends — so the call is fast. Expedia's check-in, check-out and same-day booking cut-
    off are read from Partner Central (the property's) and kept for 10 minutes, so the first read of a
    property can take up to about 25 seconds; when Partner Central does not answer in time they read
    `null`. For Booking.com, `lastPushedAt` and `lastPushError` say whether the window reached every
    Booking.com room.

    Returns `403 listing_inactive` when the listing is inactive, `404` when it is not in this workspace.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingSettingsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetListingSettingsResponse200 | None:
    """ Get a listing's booking settings

     A listing's booking settings on every channel it is connected to: advance notice, booking window,
    Instant Book, preparation time, check-in, check-out and the same-day booking cut-off
    (`sameDayCutoff`).

    `settings` holds the listing's own values. `channels.<channel>` gives, per setting, the value the
    channel has (`value`), whether this endpoint can change it there (`supported`), and where it comes
    from (`source`): `listing` (the listing's own value), `channel` (a value set for that channel only)
    or `channel_default` (nothing set — the channel keeps its own, for example what was set in the
    Booking.com Extranet).

    Values are Repull's stored copies — Airbnb's synced settings, and the Booking.com advance booking
    window Repull sends — so the call is fast. Expedia's check-in, check-out and same-day booking cut-
    off are read from Partner Central (the property's) and kept for 10 minutes, so the first read of a
    property can take up to about 25 seconds; when Partner Central does not answer in time they read
    `null`. For Booking.com, `lastPushedAt` and `lastPushError` say whether the window reached every
    Booking.com room.

    Returns `403 listing_inactive` when the listing is inactive, `404` when it is not in this workspace.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingSettingsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
