from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_expedia_listing_rate_plan_response_200 import DeleteExpediaListingRatePlanResponse200
from ...models.delete_expedia_listing_rate_plan_response_202 import DeleteExpediaListingRatePlanResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    rate_plan_id: str,
    *,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/channels/expedia/listings/{id}/rates/{rate_plan_id}".format(id=quote(str(id), safe=""),rate_plan_id=quote(str(rate_plan_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteExpediaListingRatePlanResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = DeleteExpediaListingRatePlanResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error]:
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
    wait: bool | Unset = UNSET,

) -> Response[DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error]:
    """ Delete a rate plan

     Deletes the plan on Expedia. The linked package plan Partner Central creates with a standard plan
    (`packageRatePlanId` in the create answer) is a plan of its own and stays until it is deleted too
    (seen live Dec 1).

    Args:
        id (int):
        rate_plan_id (str):
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
rate_plan_id=rate_plan_id,
wait=wait,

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
    wait: bool | Unset = UNSET,

) -> DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error | None:
    """ Delete a rate plan

     Deletes the plan on Expedia. The linked package plan Partner Central creates with a standard plan
    (`packageRatePlanId` in the create answer) is a plan of its own and stays until it is deleted too
    (seen live Dec 1).

    Args:
        id (int):
        rate_plan_id (str):
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error
     """


    return sync_detailed(
        id=id,
rate_plan_id=rate_plan_id,
client=client,
wait=wait,

    ).parsed

async def asyncio_detailed(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    wait: bool | Unset = UNSET,

) -> Response[DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error]:
    """ Delete a rate plan

     Deletes the plan on Expedia. The linked package plan Partner Central creates with a standard plan
    (`packageRatePlanId` in the create answer) is a plan of its own and stays until it is deleted too
    (seen live Dec 1).

    Args:
        id (int):
        rate_plan_id (str):
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
rate_plan_id=rate_plan_id,
wait=wait,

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
    wait: bool | Unset = UNSET,

) -> DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error | None:
    """ Delete a rate plan

     Deletes the plan on Expedia. The linked package plan Partner Central creates with a standard plan
    (`packageRatePlanId` in the create answer) is a plan of its own and stays until it is deleted too
    (seen live Dec 1).

    Args:
        id (int):
        rate_plan_id (str):
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteExpediaListingRatePlanResponse200 | DeleteExpediaListingRatePlanResponse202 | Error
     """


    return (await asyncio_detailed(
        id=id,
rate_plan_id=rate_plan_id,
client=client,
wait=wait,

    )).parsed
