from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.airbnb_reservation_detail_response import AirbnbReservationDetailResponse
from ...models.error import Error
from typing import cast



def _get_kwargs(
    code: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/reservations/{code}".format(code=quote(str(code), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AirbnbReservationDetailResponse | Error | None:
    if response.status_code == 200:
        response_200 = AirbnbReservationDetailResponse.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AirbnbReservationDetailResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    code: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[AirbnbReservationDetailResponse | Error]:
    """ Get Airbnb reservation

     **Deprecated** — use `GET /v1/reservations/{code}?include=channel_data`, which does the same for
    every channel. This endpoint keeps working; every response carries `Deprecation: true` and a `Link`
    to the [migration guide](https://repull.dev/docs/channel-endpoints-migration#airbnb-reservations).
    It is removed only once no one calls it.

    Fetch a single Airbnb reservation by Airbnb confirmation code (e.g. `HMABCDEF12`).

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Args:
        code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbReservationDetailResponse | Error]
     """


    kwargs = _get_kwargs(
        code=code,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    code: str,
    *,
    client: AuthenticatedClient | Client,

) -> AirbnbReservationDetailResponse | Error | None:
    """ Get Airbnb reservation

     **Deprecated** — use `GET /v1/reservations/{code}?include=channel_data`, which does the same for
    every channel. This endpoint keeps working; every response carries `Deprecation: true` and a `Link`
    to the [migration guide](https://repull.dev/docs/channel-endpoints-migration#airbnb-reservations).
    It is removed only once no one calls it.

    Fetch a single Airbnb reservation by Airbnb confirmation code (e.g. `HMABCDEF12`).

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Args:
        code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbReservationDetailResponse | Error
     """


    return sync_detailed(
        code=code,
client=client,

    ).parsed

async def asyncio_detailed(
    code: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[AirbnbReservationDetailResponse | Error]:
    """ Get Airbnb reservation

     **Deprecated** — use `GET /v1/reservations/{code}?include=channel_data`, which does the same for
    every channel. This endpoint keeps working; every response carries `Deprecation: true` and a `Link`
    to the [migration guide](https://repull.dev/docs/channel-endpoints-migration#airbnb-reservations).
    It is removed only once no one calls it.

    Fetch a single Airbnb reservation by Airbnb confirmation code (e.g. `HMABCDEF12`).

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Args:
        code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbReservationDetailResponse | Error]
     """


    kwargs = _get_kwargs(
        code=code,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    code: str,
    *,
    client: AuthenticatedClient | Client,

) -> AirbnbReservationDetailResponse | Error | None:
    """ Get Airbnb reservation

     **Deprecated** — use `GET /v1/reservations/{code}?include=channel_data`, which does the same for
    every channel. This endpoint keeps working; every response carries `Deprecation: true` and a `Link`
    to the [migration guide](https://repull.dev/docs/channel-endpoints-migration#airbnb-reservations).
    It is removed only once no one calls it.

    Fetch a single Airbnb reservation by Airbnb confirmation code (e.g. `HMABCDEF12`).

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Args:
        code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbReservationDetailResponse | Error
     """


    return (await asyncio_detailed(
        code=code,
client=client,

    )).parsed
