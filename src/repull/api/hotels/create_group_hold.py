from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.group_hold import GroupHold
from ...models.group_hold_create_request import GroupHoldCreateRequest
from typing import cast



def _get_kwargs(
    *,
    body: GroupHoldCreateRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/group-holds",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GroupHold | None:
    if response.status_code == 201:
        response_201 = GroupHold.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GroupHold]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GroupHoldCreateRequest,

) -> Response[Error | GroupHold]:
    """ Create a group hold

     Holds `quantity` units of each listing (room type) for every night from `startDate` to the night
    before `endDate` (a line may narrow its own dates), in the property's PMS first, then here.
    `status`: `confirmed` (contracted), `tentative` (default) or `inquiry` (a lead). Book the group's
    rooms with `POST /v1/reservations` → `groupHoldId`; release what is left with `DELETE /v1/group-
    holds/{id}`.

    ### Providers

    | Provider | Group holds |
    |---|---|
    | Cloudbeds | ✓ (allotment blocks). Each hold belongs to a Cloudbeds group: send its `groupCode`, or
    one is created where the account allows it — otherwise `422 pms_rejected` says to create the group
    in Cloudbeds. |
    | Mews, Booking.com, tiket.com, vacation-rental PMSs | `422 pms_write_unsupported` |

    `GET /v1/listings/{id}` → `capabilities.inventory.groupHolds` says what each listing supports.

    The connection's write policy applies: with `reservations.api` off, `409 pms_writes_off`.

    Args:
        body (GroupHoldCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GroupHold]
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
    body: GroupHoldCreateRequest,

) -> Error | GroupHold | None:
    """ Create a group hold

     Holds `quantity` units of each listing (room type) for every night from `startDate` to the night
    before `endDate` (a line may narrow its own dates), in the property's PMS first, then here.
    `status`: `confirmed` (contracted), `tentative` (default) or `inquiry` (a lead). Book the group's
    rooms with `POST /v1/reservations` → `groupHoldId`; release what is left with `DELETE /v1/group-
    holds/{id}`.

    ### Providers

    | Provider | Group holds |
    |---|---|
    | Cloudbeds | ✓ (allotment blocks). Each hold belongs to a Cloudbeds group: send its `groupCode`, or
    one is created where the account allows it — otherwise `422 pms_rejected` says to create the group
    in Cloudbeds. |
    | Mews, Booking.com, tiket.com, vacation-rental PMSs | `422 pms_write_unsupported` |

    `GET /v1/listings/{id}` → `capabilities.inventory.groupHolds` says what each listing supports.

    The connection's write policy applies: with `reservations.api` off, `409 pms_writes_off`.

    Args:
        body (GroupHoldCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GroupHold
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GroupHoldCreateRequest,

) -> Response[Error | GroupHold]:
    """ Create a group hold

     Holds `quantity` units of each listing (room type) for every night from `startDate` to the night
    before `endDate` (a line may narrow its own dates), in the property's PMS first, then here.
    `status`: `confirmed` (contracted), `tentative` (default) or `inquiry` (a lead). Book the group's
    rooms with `POST /v1/reservations` → `groupHoldId`; release what is left with `DELETE /v1/group-
    holds/{id}`.

    ### Providers

    | Provider | Group holds |
    |---|---|
    | Cloudbeds | ✓ (allotment blocks). Each hold belongs to a Cloudbeds group: send its `groupCode`, or
    one is created where the account allows it — otherwise `422 pms_rejected` says to create the group
    in Cloudbeds. |
    | Mews, Booking.com, tiket.com, vacation-rental PMSs | `422 pms_write_unsupported` |

    `GET /v1/listings/{id}` → `capabilities.inventory.groupHolds` says what each listing supports.

    The connection's write policy applies: with `reservations.api` off, `409 pms_writes_off`.

    Args:
        body (GroupHoldCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GroupHold]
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
    body: GroupHoldCreateRequest,

) -> Error | GroupHold | None:
    """ Create a group hold

     Holds `quantity` units of each listing (room type) for every night from `startDate` to the night
    before `endDate` (a line may narrow its own dates), in the property's PMS first, then here.
    `status`: `confirmed` (contracted), `tentative` (default) or `inquiry` (a lead). Book the group's
    rooms with `POST /v1/reservations` → `groupHoldId`; release what is left with `DELETE /v1/group-
    holds/{id}`.

    ### Providers

    | Provider | Group holds |
    |---|---|
    | Cloudbeds | ✓ (allotment blocks). Each hold belongs to a Cloudbeds group: send its `groupCode`, or
    one is created where the account allows it — otherwise `422 pms_rejected` says to create the group
    in Cloudbeds. |
    | Mews, Booking.com, tiket.com, vacation-rental PMSs | `422 pms_write_unsupported` |

    `GET /v1/listings/{id}` → `capabilities.inventory.groupHolds` says what each listing supports.

    The connection's write policy applies: with `reservations.api` off, `409 pms_writes_off`.

    Args:
        body (GroupHoldCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GroupHold
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
