from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.rate_plan_response import RatePlanResponse
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    rate_plan_id: str,
    *,
    property_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["propertyId"] = property_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}/rate-plans/{rate_plan_id}".format(id=quote(str(id), safe=""),rate_plan_id=quote(str(rate_plan_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RatePlanResponse | None:
    if response.status_code == 200:
        response_200 = RatePlanResponse.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RatePlanResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    property_id: str | Unset = UNSET,

) -> Response[Error | RatePlanResponse]:
    """ Get a rate plan

     One rate plan of the listing, read live from the channel.

    Args:
        id (int):
        rate_plan_id (str):
        property_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RatePlanResponse]
     """


    kwargs = _get_kwargs(
        id=id,
rate_plan_id=rate_plan_id,
property_id=property_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    property_id: str | Unset = UNSET,

) -> Error | RatePlanResponse | None:
    """ Get a rate plan

     One rate plan of the listing, read live from the channel.

    Args:
        id (int):
        rate_plan_id (str):
        property_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RatePlanResponse
     """


    return sync_detailed(
        id=id,
rate_plan_id=rate_plan_id,
client=client,
property_id=property_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    property_id: str | Unset = UNSET,

) -> Response[Error | RatePlanResponse]:
    """ Get a rate plan

     One rate plan of the listing, read live from the channel.

    Args:
        id (int):
        rate_plan_id (str):
        property_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RatePlanResponse]
     """


    kwargs = _get_kwargs(
        id=id,
rate_plan_id=rate_plan_id,
property_id=property_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    property_id: str | Unset = UNSET,

) -> Error | RatePlanResponse | None:
    """ Get a rate plan

     One rate plan of the listing, read live from the channel.

    Args:
        id (int):
        rate_plan_id (str):
        property_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RatePlanResponse
     """


    return (await asyncio_detailed(
        id=id,
rate_plan_id=rate_plan_id,
client=client,
property_id=property_id,

    )).parsed
