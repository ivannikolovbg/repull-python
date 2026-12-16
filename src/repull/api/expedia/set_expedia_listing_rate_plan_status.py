from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_expedia_listing_rate_plan_status_body import SetExpediaListingRatePlanStatusBody
from ...models.set_expedia_listing_rate_plan_status_response_200 import SetExpediaListingRatePlanStatusResponse200
from ...models.set_expedia_listing_rate_plan_status_response_202 import SetExpediaListingRatePlanStatusResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    rate_plan_id: str,
    *,
    body: SetExpediaListingRatePlanStatusBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/expedia/listings/{id}/rates/{rate_plan_id}/status".format(id=quote(str(id), safe=""),rate_plan_id=quote(str(rate_plan_id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202 | None:
    if response.status_code == 200:
        response_200 = SetExpediaListingRatePlanStatusResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = SetExpediaListingRatePlanStatusResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202]:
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
    body: SetExpediaListingRatePlanStatusBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202]:
    """ Activate or deactivate a rate plan

     **Deprecated** — use `PATCH /v1/listings/{id}/rate-plans/expedia:{ratePlanId} with `active``, which
    does the same for every channel. This endpoint keeps working; every response carries `Deprecation:
    true` and a `Link` to the [migration guide](https://repull.dev/docs/channel-endpoints-
    migration#expedia-rates). It is removed only once no one calls it.

    `active: false` deactivates, `true` reactivates. A linked package plan follows its parent.

    Args:
        id (int):
        rate_plan_id (str):
        wait (bool | Unset):
        body (SetExpediaListingRatePlanStatusBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
rate_plan_id=rate_plan_id,
body=body,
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
    body: SetExpediaListingRatePlanStatusBody,
    wait: bool | Unset = UNSET,

) -> Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202 | None:
    """ Activate or deactivate a rate plan

     **Deprecated** — use `PATCH /v1/listings/{id}/rate-plans/expedia:{ratePlanId} with `active``, which
    does the same for every channel. This endpoint keeps working; every response carries `Deprecation:
    true` and a `Link` to the [migration guide](https://repull.dev/docs/channel-endpoints-
    migration#expedia-rates). It is removed only once no one calls it.

    `active: false` deactivates, `true` reactivates. A linked package plan follows its parent.

    Args:
        id (int):
        rate_plan_id (str):
        wait (bool | Unset):
        body (SetExpediaListingRatePlanStatusBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202
     """


    return sync_detailed(
        id=id,
rate_plan_id=rate_plan_id,
client=client,
body=body,
wait=wait,

    ).parsed

async def asyncio_detailed(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetExpediaListingRatePlanStatusBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202]:
    """ Activate or deactivate a rate plan

     **Deprecated** — use `PATCH /v1/listings/{id}/rate-plans/expedia:{ratePlanId} with `active``, which
    does the same for every channel. This endpoint keeps working; every response carries `Deprecation:
    true` and a `Link` to the [migration guide](https://repull.dev/docs/channel-endpoints-
    migration#expedia-rates). It is removed only once no one calls it.

    `active: false` deactivates, `true` reactivates. A linked package plan follows its parent.

    Args:
        id (int):
        rate_plan_id (str):
        wait (bool | Unset):
        body (SetExpediaListingRatePlanStatusBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
rate_plan_id=rate_plan_id,
body=body,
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
    body: SetExpediaListingRatePlanStatusBody,
    wait: bool | Unset = UNSET,

) -> Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202 | None:
    """ Activate or deactivate a rate plan

     **Deprecated** — use `PATCH /v1/listings/{id}/rate-plans/expedia:{ratePlanId} with `active``, which
    does the same for every channel. This endpoint keeps working; every response carries `Deprecation:
    true` and a `Link` to the [migration guide](https://repull.dev/docs/channel-endpoints-
    migration#expedia-rates). It is removed only once no one calls it.

    `active: false` deactivates, `true` reactivates. A linked package plan follows its parent.

    Args:
        id (int):
        rate_plan_id (str):
        wait (bool | Unset):
        body (SetExpediaListingRatePlanStatusBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetExpediaListingRatePlanStatusResponse200 | SetExpediaListingRatePlanStatusResponse202
     """


    return (await asyncio_detailed(
        id=id,
rate_plan_id=rate_plan_id,
client=client,
body=body,
wait=wait,

    )).parsed
