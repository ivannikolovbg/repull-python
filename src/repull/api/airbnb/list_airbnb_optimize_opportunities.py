from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.airbnb_optimize_workspace_response import AirbnbOptimizeWorkspaceResponse
from ...models.error import Error
from ...models.list_airbnb_optimize_opportunities_state import ListAirbnbOptimizeOpportunitiesState
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    state: ListAirbnbOptimizeOpportunitiesState | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    include_total: bool | Unset = True,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state.value

    params["state"] = json_state

    params["listing_id"] = listing_id

    params["limit"] = limit

    params["cursor"] = cursor

    params["offset"] = offset

    params["include_total"] = include_total


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/optimize",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AirbnbOptimizeWorkspaceResponse | Any | Error | None:
    if response.status_code == 200:
        response_200 = AirbnbOptimizeWorkspaceResponse.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AirbnbOptimizeWorkspaceResponse | Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    state: ListAirbnbOptimizeOpportunitiesState | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    include_total: bool | Unset = True,

) -> Response[AirbnbOptimizeWorkspaceResponse | Any | Error]:
    """ List Optimize for Airbnb opportunities across the workspace

     Every listing with Optimize for Airbnb opportunities Airbnb still offers (withdrawn ones are left
    out), with each opportunity's state and latest decision, plus `feature`: how many of the workspace's
    Airbnb accounts Airbnb has switched the feature on for. Inactive listings are left out.

    Opt several in or out at once with `POST /v1/channels/airbnb/optimize/bulk`. Airbnb's demand insight
    is not a guarantee of bookings.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        state (ListAirbnbOptimizeOpportunitiesState | Unset):
        listing_id (int | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        offset (int | Unset):
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbOptimizeWorkspaceResponse | Any | Error]
     """


    kwargs = _get_kwargs(
        state=state,
listing_id=listing_id,
limit=limit,
cursor=cursor,
offset=offset,
include_total=include_total,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    state: ListAirbnbOptimizeOpportunitiesState | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    include_total: bool | Unset = True,

) -> AirbnbOptimizeWorkspaceResponse | Any | Error | None:
    """ List Optimize for Airbnb opportunities across the workspace

     Every listing with Optimize for Airbnb opportunities Airbnb still offers (withdrawn ones are left
    out), with each opportunity's state and latest decision, plus `feature`: how many of the workspace's
    Airbnb accounts Airbnb has switched the feature on for. Inactive listings are left out.

    Opt several in or out at once with `POST /v1/channels/airbnb/optimize/bulk`. Airbnb's demand insight
    is not a guarantee of bookings.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        state (ListAirbnbOptimizeOpportunitiesState | Unset):
        listing_id (int | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        offset (int | Unset):
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbOptimizeWorkspaceResponse | Any | Error
     """


    return sync_detailed(
        client=client,
state=state,
listing_id=listing_id,
limit=limit,
cursor=cursor,
offset=offset,
include_total=include_total,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    state: ListAirbnbOptimizeOpportunitiesState | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    include_total: bool | Unset = True,

) -> Response[AirbnbOptimizeWorkspaceResponse | Any | Error]:
    """ List Optimize for Airbnb opportunities across the workspace

     Every listing with Optimize for Airbnb opportunities Airbnb still offers (withdrawn ones are left
    out), with each opportunity's state and latest decision, plus `feature`: how many of the workspace's
    Airbnb accounts Airbnb has switched the feature on for. Inactive listings are left out.

    Opt several in or out at once with `POST /v1/channels/airbnb/optimize/bulk`. Airbnb's demand insight
    is not a guarantee of bookings.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        state (ListAirbnbOptimizeOpportunitiesState | Unset):
        listing_id (int | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        offset (int | Unset):
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbOptimizeWorkspaceResponse | Any | Error]
     """


    kwargs = _get_kwargs(
        state=state,
listing_id=listing_id,
limit=limit,
cursor=cursor,
offset=offset,
include_total=include_total,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    state: ListAirbnbOptimizeOpportunitiesState | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    include_total: bool | Unset = True,

) -> AirbnbOptimizeWorkspaceResponse | Any | Error | None:
    """ List Optimize for Airbnb opportunities across the workspace

     Every listing with Optimize for Airbnb opportunities Airbnb still offers (withdrawn ones are left
    out), with each opportunity's state and latest decision, plus `feature`: how many of the workspace's
    Airbnb accounts Airbnb has switched the feature on for. Inactive listings are left out.

    Opt several in or out at once with `POST /v1/channels/airbnb/optimize/bulk`. Airbnb's demand insight
    is not a guarantee of bookings.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        state (ListAirbnbOptimizeOpportunitiesState | Unset):
        listing_id (int | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        offset (int | Unset):
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbOptimizeWorkspaceResponse | Any | Error
     """


    return (await asyncio_detailed(
        client=client,
state=state,
listing_id=listing_id,
limit=limit,
cursor=cursor,
offset=offset,
include_total=include_total,

    )).parsed
