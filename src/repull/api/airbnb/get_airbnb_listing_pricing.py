from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from typing import cast



def _get_kwargs(
    id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/listings/{id}/pricing".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error]:
    r""" Get Airbnb pricing

     Read the current pricing config (base price, weekend uplift, length-of-stay discounts, smart-pricing
    bounds) for an Airbnb listing.

    `model` is the listing's Airbnb pricing-and-availability model: `{ modelType, inModelTransition,
    updatedAt }`, where `modelType` is `STANDARD`, `LOS_RECORD` or `RATE_PLAN` (null when Airbnb has
    none set) and `inModelTransition` is true while Airbnb moves the listing between models. It is kept
    current by `PUT .../pricing` `type: \"model\"`, by `POST /v1/listings/{id}/pull/airbnb` and by the
    Airbnb import. When Repull has not stored it yet, a Full access connection reads it from Airbnb
    once; `model` is `null` when the model is not known.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    r""" Get Airbnb pricing

     Read the current pricing config (base price, weekend uplift, length-of-stay discounts, smart-pricing
    bounds) for an Airbnb listing.

    `model` is the listing's Airbnb pricing-and-availability model: `{ modelType, inModelTransition,
    updatedAt }`, where `modelType` is `STANDARD`, `LOS_RECORD` or `RATE_PLAN` (null when Airbnb has
    none set) and `inModelTransition` is true while Airbnb moves the listing between models. It is kept
    current by `PUT .../pricing` `type: \"model\"`, by `POST /v1/listings/{id}/pull/airbnb` and by the
    Airbnb import. When Repull has not stored it yet, a Full access connection reads it from Airbnb
    once; `model` is `null` when the model is not known.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error]:
    r""" Get Airbnb pricing

     Read the current pricing config (base price, weekend uplift, length-of-stay discounts, smart-pricing
    bounds) for an Airbnb listing.

    `model` is the listing's Airbnb pricing-and-availability model: `{ modelType, inModelTransition,
    updatedAt }`, where `modelType` is `STANDARD`, `LOS_RECORD` or `RATE_PLAN` (null when Airbnb has
    none set) and `inModelTransition` is true while Airbnb moves the listing between models. It is kept
    current by `PUT .../pricing` `type: \"model\"`, by `POST /v1/listings/{id}/pull/airbnb` and by the
    Airbnb import. When Repull has not stored it yet, a Full access connection reads it from Airbnb
    once; `model` is `null` when the model is not known.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    r""" Get Airbnb pricing

     Read the current pricing config (base price, weekend uplift, length-of-stay discounts, smart-pricing
    bounds) for an Airbnb listing.

    `model` is the listing's Airbnb pricing-and-availability model: `{ modelType, inModelTransition,
    updatedAt }`, where `modelType` is `STANDARD`, `LOS_RECORD` or `RATE_PLAN` (null when Airbnb has
    none set) and `inModelTransition` is true while Airbnb moves the listing between models. It is kept
    current by `PUT .../pricing` `type: \"model\"`, by `POST /v1/listings/{id}/pull/airbnb` and by the
    Airbnb import. When Repull has not stored it yet, a Full access connection reads it from Airbnb
    once; `model` is `null` when the model is not known.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
