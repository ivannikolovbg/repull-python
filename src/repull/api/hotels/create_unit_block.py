from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.unit_block import UnitBlock
from ...models.unit_block_create_request import UnitBlockCreateRequest
from typing import cast



def _get_kwargs(
    *,
    body: UnitBlockCreateRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/unit-blocks",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UnitBlock | None:
    if response.status_code == 201:
        response_201 = UnitBlock.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UnitBlock]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UnitBlockCreateRequest,

) -> Response[Error | UnitBlock]:
    """ Block units

     Takes units out of sale in the property's PMS, then records the block here. One block may cover
    units of several room types of one property.

    - `blocked` — out of sale (owner stay, event).
    - `out_of_service` — out of order (maintenance).
    - `hold` — kept for a guest (`guest`) for `holdHours`; when it lapses the PMS releases the units.

    `endDate` is exclusive, like a checkout date. Units come from `GET /v1/listings/{id}/units`.

    ### Providers

    | Provider | `blocked` / `out_of_service` | `hold` |
    |---|---|---|
    | Cloudbeds | ✓ (room blocks) | ✓ (courtesy hold; needs `guest.email` and `guest.phone`, up to 8,760
    hours) |
    | Mews, Booking.com, tiket.com, vacation-rental PMSs | `422 pms_write_unsupported` | `422
    pms_write_unsupported` |

    `GET /v1/listings/{id}` → `capabilities.inventory` says what each listing supports.

    The connection's write policy applies: with `reservations.api` off, `409 pms_writes_off`.

    Args:
        body (UnitBlockCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnitBlock]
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
    body: UnitBlockCreateRequest,

) -> Error | UnitBlock | None:
    """ Block units

     Takes units out of sale in the property's PMS, then records the block here. One block may cover
    units of several room types of one property.

    - `blocked` — out of sale (owner stay, event).
    - `out_of_service` — out of order (maintenance).
    - `hold` — kept for a guest (`guest`) for `holdHours`; when it lapses the PMS releases the units.

    `endDate` is exclusive, like a checkout date. Units come from `GET /v1/listings/{id}/units`.

    ### Providers

    | Provider | `blocked` / `out_of_service` | `hold` |
    |---|---|---|
    | Cloudbeds | ✓ (room blocks) | ✓ (courtesy hold; needs `guest.email` and `guest.phone`, up to 8,760
    hours) |
    | Mews, Booking.com, tiket.com, vacation-rental PMSs | `422 pms_write_unsupported` | `422
    pms_write_unsupported` |

    `GET /v1/listings/{id}` → `capabilities.inventory` says what each listing supports.

    The connection's write policy applies: with `reservations.api` off, `409 pms_writes_off`.

    Args:
        body (UnitBlockCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnitBlock
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UnitBlockCreateRequest,

) -> Response[Error | UnitBlock]:
    """ Block units

     Takes units out of sale in the property's PMS, then records the block here. One block may cover
    units of several room types of one property.

    - `blocked` — out of sale (owner stay, event).
    - `out_of_service` — out of order (maintenance).
    - `hold` — kept for a guest (`guest`) for `holdHours`; when it lapses the PMS releases the units.

    `endDate` is exclusive, like a checkout date. Units come from `GET /v1/listings/{id}/units`.

    ### Providers

    | Provider | `blocked` / `out_of_service` | `hold` |
    |---|---|---|
    | Cloudbeds | ✓ (room blocks) | ✓ (courtesy hold; needs `guest.email` and `guest.phone`, up to 8,760
    hours) |
    | Mews, Booking.com, tiket.com, vacation-rental PMSs | `422 pms_write_unsupported` | `422
    pms_write_unsupported` |

    `GET /v1/listings/{id}` → `capabilities.inventory` says what each listing supports.

    The connection's write policy applies: with `reservations.api` off, `409 pms_writes_off`.

    Args:
        body (UnitBlockCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnitBlock]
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
    body: UnitBlockCreateRequest,

) -> Error | UnitBlock | None:
    """ Block units

     Takes units out of sale in the property's PMS, then records the block here. One block may cover
    units of several room types of one property.

    - `blocked` — out of sale (owner stay, event).
    - `out_of_service` — out of order (maintenance).
    - `hold` — kept for a guest (`guest`) for `holdHours`; when it lapses the PMS releases the units.

    `endDate` is exclusive, like a checkout date. Units come from `GET /v1/listings/{id}/units`.

    ### Providers

    | Provider | `blocked` / `out_of_service` | `hold` |
    |---|---|---|
    | Cloudbeds | ✓ (room blocks) | ✓ (courtesy hold; needs `guest.email` and `guest.phone`, up to 8,760
    hours) |
    | Mews, Booking.com, tiket.com, vacation-rental PMSs | `422 pms_write_unsupported` | `422
    pms_write_unsupported` |

    `GET /v1/listings/{id}` → `capabilities.inventory` says what each listing supports.

    The connection's write policy applies: with `reservations.api` off, `409 pms_writes_off`.

    Args:
        body (UnitBlockCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnitBlock
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
