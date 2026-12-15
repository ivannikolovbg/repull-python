from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_airbnb_listing_contract_response_200 import DeleteAirbnbListingContractResponse200
from ...models.error import Error
from typing import cast



def _get_kwargs(
    id: str,
    locale: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/channels/airbnb/listings/{id}/contracts/{locale}".format(id=quote(str(id), safe=""),locale=quote(str(locale), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DeleteAirbnbListingContractResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteAirbnbListingContractResponse200.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DeleteAirbnbListingContractResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    locale: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[DeleteAirbnbListingContractResponse200 | Error]:
    r""" Delete Airbnb listing contract file

     Remove one language's file. Deleting the last file deletes the whole contract (`contractDeleted:
    true`), reasons included. Sends `listing.contract.status_changed` with `status: \"deleted\"`. Needs
    Full access.

    Guide: https://repull.dev/docs/channels/airbnb/contracts#delete-a-language.

    Args:
        id (str):
        locale (str):  Example: en.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteAirbnbListingContractResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
locale=locale,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    locale: str,
    *,
    client: AuthenticatedClient | Client,

) -> DeleteAirbnbListingContractResponse200 | Error | None:
    r""" Delete Airbnb listing contract file

     Remove one language's file. Deleting the last file deletes the whole contract (`contractDeleted:
    true`), reasons included. Sends `listing.contract.status_changed` with `status: \"deleted\"`. Needs
    Full access.

    Guide: https://repull.dev/docs/channels/airbnb/contracts#delete-a-language.

    Args:
        id (str):
        locale (str):  Example: en.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteAirbnbListingContractResponse200 | Error
     """


    return sync_detailed(
        id=id,
locale=locale,
client=client,

    ).parsed

async def asyncio_detailed(
    id: str,
    locale: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[DeleteAirbnbListingContractResponse200 | Error]:
    r""" Delete Airbnb listing contract file

     Remove one language's file. Deleting the last file deletes the whole contract (`contractDeleted:
    true`), reasons included. Sends `listing.contract.status_changed` with `status: \"deleted\"`. Needs
    Full access.

    Guide: https://repull.dev/docs/channels/airbnb/contracts#delete-a-language.

    Args:
        id (str):
        locale (str):  Example: en.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteAirbnbListingContractResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
locale=locale,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    locale: str,
    *,
    client: AuthenticatedClient | Client,

) -> DeleteAirbnbListingContractResponse200 | Error | None:
    r""" Delete Airbnb listing contract file

     Remove one language's file. Deleting the last file deletes the whole contract (`contractDeleted:
    true`), reasons included. Sends `listing.contract.status_changed` with `status: \"deleted\"`. Needs
    Full access.

    Guide: https://repull.dev/docs/channels/airbnb/contracts#delete-a-language.

    Args:
        id (str):
        locale (str):  Example: en.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteAirbnbListingContractResponse200 | Error
     """


    return (await asyncio_detailed(
        id=id,
locale=locale,
client=client,

    )).parsed
