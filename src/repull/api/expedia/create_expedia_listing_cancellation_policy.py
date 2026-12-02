from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_expedia_listing_cancellation_policy_body import CreateExpediaListingCancellationPolicyBody
from ...models.create_expedia_listing_cancellation_policy_response_201 import CreateExpediaListingCancellationPolicyResponse201
from ...models.create_expedia_listing_cancellation_policy_response_202 import CreateExpediaListingCancellationPolicyResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: CreateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/expedia/listings/{id}/cancellation".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error | None:
    if response.status_code == 201:
        response_201 = CreateExpediaListingCancellationPolicyResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 202:
        response_202 = CreateExpediaListingCancellationPolicyResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error]:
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
    body: CreateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> Response[CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error]:
    """ Create a cancellation policy

     A new policy applied to rate plans (default: this room type's). Partner Central keeps a policy only
    while a rate plan uses it; there is no delete.

    Args:
        id (int):
        wait (bool | Unset):
        body (CreateExpediaListingCancellationPolicyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error]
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
    body: CreateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error | None:
    """ Create a cancellation policy

     A new policy applied to rate plans (default: this room type's). Partner Central keeps a policy only
    while a rate plan uses it; there is no delete.

    Args:
        id (int):
        wait (bool | Unset):
        body (CreateExpediaListingCancellationPolicyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error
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
    body: CreateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> Response[CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error]:
    """ Create a cancellation policy

     A new policy applied to rate plans (default: this room type's). Partner Central keeps a policy only
    while a rate plan uses it; there is no delete.

    Args:
        id (int):
        wait (bool | Unset):
        body (CreateExpediaListingCancellationPolicyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error]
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
    body: CreateExpediaListingCancellationPolicyBody,
    wait: bool | Unset = UNSET,

) -> CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error | None:
    """ Create a cancellation policy

     A new policy applied to rate plans (default: this room type's). Partner Central keeps a policy only
    while a rate plan uses it; there is no delete.

    Args:
        id (int):
        wait (bool | Unset):
        body (CreateExpediaListingCancellationPolicyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateExpediaListingCancellationPolicyResponse201 | CreateExpediaListingCancellationPolicyResponse202 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
wait=wait,

    )).parsed
