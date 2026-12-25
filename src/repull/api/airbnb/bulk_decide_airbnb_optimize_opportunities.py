from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.airbnb_optimize_bulk_request import AirbnbOptimizeBulkRequest
from ...models.airbnb_optimize_bulk_response import AirbnbOptimizeBulkResponse
from ...models.error import Error
from typing import cast



def _get_kwargs(
    *,
    body: AirbnbOptimizeBulkRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/airbnb/optimize/bulk",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AirbnbOptimizeBulkResponse | Any | Error | None:
    if response.status_code == 200:
        response_200 = AirbnbOptimizeBulkResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AirbnbOptimizeBulkResponse | Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbOptimizeBulkRequest,

) -> Response[AirbnbOptimizeBulkResponse | Any | Error]:
    """ Opt in or out of many Optimize for Airbnb opportunities

     Opt up to 100 opportunities in (`activated: true`) or out (`activated: false`) in one call. Each
    item works like `POST /v1/channels/airbnb/listings/{id}/optimize/{opportunityId}` and gets its own
    result — `ok`, the `status` the single call would answer and, on failure, `error.code` (the same
    `optimize_*` codes) — so one refusal doesn't stop the rest. An item with `status: 202` was accepted
    by Airbnb while its nights are still being closed on the other channels.

    Items not reached within the call, or skipped after Airbnb refused the feature for the whole app,
    come back in `deferred`: send them again. Any inactive listing refuses the whole request with `403
    listing_inactive`, naming every one.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        body (AirbnbOptimizeBulkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbOptimizeBulkResponse | Any | Error]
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
    body: AirbnbOptimizeBulkRequest,

) -> AirbnbOptimizeBulkResponse | Any | Error | None:
    """ Opt in or out of many Optimize for Airbnb opportunities

     Opt up to 100 opportunities in (`activated: true`) or out (`activated: false`) in one call. Each
    item works like `POST /v1/channels/airbnb/listings/{id}/optimize/{opportunityId}` and gets its own
    result — `ok`, the `status` the single call would answer and, on failure, `error.code` (the same
    `optimize_*` codes) — so one refusal doesn't stop the rest. An item with `status: 202` was accepted
    by Airbnb while its nights are still being closed on the other channels.

    Items not reached within the call, or skipped after Airbnb refused the feature for the whole app,
    come back in `deferred`: send them again. Any inactive listing refuses the whole request with `403
    listing_inactive`, naming every one.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        body (AirbnbOptimizeBulkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbOptimizeBulkResponse | Any | Error
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbOptimizeBulkRequest,

) -> Response[AirbnbOptimizeBulkResponse | Any | Error]:
    """ Opt in or out of many Optimize for Airbnb opportunities

     Opt up to 100 opportunities in (`activated: true`) or out (`activated: false`) in one call. Each
    item works like `POST /v1/channels/airbnb/listings/{id}/optimize/{opportunityId}` and gets its own
    result — `ok`, the `status` the single call would answer and, on failure, `error.code` (the same
    `optimize_*` codes) — so one refusal doesn't stop the rest. An item with `status: 202` was accepted
    by Airbnb while its nights are still being closed on the other channels.

    Items not reached within the call, or skipped after Airbnb refused the feature for the whole app,
    come back in `deferred`: send them again. Any inactive listing refuses the whole request with `403
    listing_inactive`, naming every one.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        body (AirbnbOptimizeBulkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbOptimizeBulkResponse | Any | Error]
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
    body: AirbnbOptimizeBulkRequest,

) -> AirbnbOptimizeBulkResponse | Any | Error | None:
    """ Opt in or out of many Optimize for Airbnb opportunities

     Opt up to 100 opportunities in (`activated: true`) or out (`activated: false`) in one call. Each
    item works like `POST /v1/channels/airbnb/listings/{id}/optimize/{opportunityId}` and gets its own
    result — `ok`, the `status` the single call would answer and, on failure, `error.code` (the same
    `optimize_*` codes) — so one refusal doesn't stop the rest. An item with `status: 202` was accepted
    by Airbnb while its nights are still being closed on the other channels.

    Items not reached within the call, or skipped after Airbnb refused the feature for the whole app,
    come back in `deferred`: send them again. Any inactive listing refuses the whole request with `403
    listing_inactive`, naming every one.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        body (AirbnbOptimizeBulkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbOptimizeBulkResponse | Any | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
