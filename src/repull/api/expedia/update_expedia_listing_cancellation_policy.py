from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_expedia_listing_cancellation_policy_body import UpdateExpediaListingCancellationPolicyBody
from ...models.update_expedia_listing_cancellation_policy_response_200 import UpdateExpediaListingCancellationPolicyResponse200
from ...models.update_expedia_listing_cancellation_policy_response_202 import UpdateExpediaListingCancellationPolicyResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UpdateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/expedia/listings/{id}/cancellation".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202 | None:
    if response.status_code == 200:
        response_200 = UpdateExpediaListingCancellationPolicyResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = UpdateExpediaListingCancellationPolicyResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202]:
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
    body: UpdateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202]:
    """ Update a cancellation policy

     Without `policyId`: the property's default policy — `window` 24, 48 or 72 (hours) or
    `nonrefundable`. With `policyId`: that policy's `name`, `window` (24h, 7d, 7d-14d, 14d-30d,
    nonrefundable, …) and `penalty` (first_night, two_nights, 50%, full, …). Partner Central offers each
    property its own set of windows.

    Args:
        id (int):
        wait (bool | Unset):
        body (UpdateExpediaListingCancellationPolicyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
wait=wait,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202 | None:
    """ Update a cancellation policy

     Without `policyId`: the property's default policy — `window` 24, 48 or 72 (hours) or
    `nonrefundable`. With `policyId`: that policy's `name`, `window` (24h, 7d, 7d-14d, 14d-30d,
    nonrefundable, …) and `penalty` (first_night, two_nights, 50%, full, …). Partner Central offers each
    property its own set of windows.

    Args:
        id (int):
        wait (bool | Unset):
        body (UpdateExpediaListingCancellationPolicyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
wait=wait,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202]:
    """ Update a cancellation policy

     Without `policyId`: the property's default policy — `window` 24, 48 or 72 (hours) or
    `nonrefundable`. With `policyId`: that policy's `name`, `window` (24h, 7d, 7d-14d, 14d-30d,
    nonrefundable, …) and `penalty` (first_night, two_nights, 50%, full, …). Partner Central offers each
    property its own set of windows.

    Args:
        id (int):
        wait (bool | Unset):
        body (UpdateExpediaListingCancellationPolicyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
wait=wait,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202 | None:
    """ Update a cancellation policy

     Without `policyId`: the property's default policy — `window` 24, 48 or 72 (hours) or
    `nonrefundable`. With `policyId`: that policy's `name`, `window` (24h, 7d, 7d-14d, 14d-30d,
    nonrefundable, …) and `penalty` (first_night, two_nights, 50%, full, …). Partner Central offers each
    property its own set of windows.

    Args:
        id (int):
        wait (bool | Unset):
        body (UpdateExpediaListingCancellationPolicyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateExpediaListingCancellationPolicyResponse200 | UpdateExpediaListingCancellationPolicyResponse202
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
wait=wait,

    )).parsed
