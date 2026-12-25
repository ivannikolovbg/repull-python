from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_reservation_include import GetReservationInclude
from ...models.get_reservation_response_200 import GetReservationResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    include: GetReservationInclude | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_schema, Unset):
        headers["X-Schema"] = x_schema



    

    params: dict[str, Any] = {}

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include.value

    params["include"] = json_include


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/reservations/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetReservationResponse200 | None:
    if response.status_code == 200:
        response_200 = GetReservationResponse200.from_dict(response.json())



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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetReservationResponse200]:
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
    include: GetReservationInclude | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> Response[Error | GetReservationResponse200]:
    """ Get reservation details

     Returns the full record for a single reservation, scoped to the authenticated workspace. Response
    shape is identical to a single row in `GET /v1/reservations` so SDK consumers can use the same type
    for both, plus `capabilities`: which reservation actions (accept, decline, cancel, report a no-show
    or an invalid card, change the stay, report misconduct) work on it right now, and the channel's time
    window for the window-bound ones. Returns **404** if the id does not exist OR belongs to a different
    workspace — the API never differentiates the two so caller can't enumerate other workspaces' ids.

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Args:
        id (int):
        include (GetReservationInclude | Unset):
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetReservationResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
include=include,
x_schema=x_schema,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    include: GetReservationInclude | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> Error | GetReservationResponse200 | None:
    """ Get reservation details

     Returns the full record for a single reservation, scoped to the authenticated workspace. Response
    shape is identical to a single row in `GET /v1/reservations` so SDK consumers can use the same type
    for both, plus `capabilities`: which reservation actions (accept, decline, cancel, report a no-show
    or an invalid card, change the stay, report misconduct) work on it right now, and the channel's time
    window for the window-bound ones. Returns **404** if the id does not exist OR belongs to a different
    workspace — the API never differentiates the two so caller can't enumerate other workspaces' ids.

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Args:
        id (int):
        include (GetReservationInclude | Unset):
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetReservationResponse200
     """


    return sync_detailed(
        id=id,
client=client,
include=include,
x_schema=x_schema,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    include: GetReservationInclude | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> Response[Error | GetReservationResponse200]:
    """ Get reservation details

     Returns the full record for a single reservation, scoped to the authenticated workspace. Response
    shape is identical to a single row in `GET /v1/reservations` so SDK consumers can use the same type
    for both, plus `capabilities`: which reservation actions (accept, decline, cancel, report a no-show
    or an invalid card, change the stay, report misconduct) work on it right now, and the channel's time
    window for the window-bound ones. Returns **404** if the id does not exist OR belongs to a different
    workspace — the API never differentiates the two so caller can't enumerate other workspaces' ids.

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Args:
        id (int):
        include (GetReservationInclude | Unset):
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetReservationResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
include=include,
x_schema=x_schema,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    include: GetReservationInclude | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> Error | GetReservationResponse200 | None:
    """ Get reservation details

     Returns the full record for a single reservation, scoped to the authenticated workspace. Response
    shape is identical to a single row in `GET /v1/reservations` so SDK consumers can use the same type
    for both, plus `capabilities`: which reservation actions (accept, decline, cancel, report a no-show
    or an invalid card, change the stay, report misconduct) work on it right now, and the channel's time
    window for the window-bound ones. Returns **404** if the id does not exist OR belongs to a different
    workspace — the API never differentiates the two so caller can't enumerate other workspaces' ids.

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Args:
        id (int):
        include (GetReservationInclude | Unset):
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetReservationResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
include=include,
x_schema=x_schema,

    )).parsed
