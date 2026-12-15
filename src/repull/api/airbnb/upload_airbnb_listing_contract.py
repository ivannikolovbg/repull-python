from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.upload_airbnb_listing_contract_body import UploadAirbnbListingContractBody
from ...models.upload_airbnb_listing_contract_response_202 import UploadAirbnbListingContractResponse202
from typing import cast



def _get_kwargs(
    id: str,
    locale: str,
    *,
    body: UploadAirbnbListingContractBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/airbnb/listings/{id}/contracts/{locale}".format(id=quote(str(id), safe=""),locale=quote(str(locale), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UploadAirbnbListingContractResponse202 | None:
    if response.status_code == 202:
        response_202 = UploadAirbnbListingContractResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UploadAirbnbListingContractResponse202]:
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
    body: UploadAirbnbListingContractBody,

) -> Response[Error | UploadAirbnbListingContractResponse202]:
    r""" Upload Airbnb listing contract file

     Upload the rental agreement for one language. Repull downloads the PDF from `fileUrl` (public
    `https://`, 10 MB max, PDF only — read from the file itself), uploads it to Airbnb and answers `202`
    with `state: \"in_review\"`: Airbnb checks every file (about a minute) before guests see it. Repull
    follows the check and sends `listing.contract.status_changed` with `active`, `failed` or
    `check_timed_out`.

    - **The listing's first file needs `reasons`.** Without them the request is refused before anything
    is sent to Airbnb.
    - **Another language** adds a file; reasons are optional (when sent, they replace the contract's
    reasons).
    - **The same language again** replaces the file: the current one stays live until the new one passes
    the check (`replacesActiveFile: true`).
    - The file must be a blank template: no guest names or other personal information.

    Needs Full access. Send an `Idempotency-Key` to retry safely.

    Guide: https://repull.dev/docs/channels/airbnb/contracts.

    Args:
        id (str):
        locale (str):  Example: en.
        body (UploadAirbnbListingContractBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UploadAirbnbListingContractResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
locale=locale,
body=body,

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
    body: UploadAirbnbListingContractBody,

) -> Error | UploadAirbnbListingContractResponse202 | None:
    r""" Upload Airbnb listing contract file

     Upload the rental agreement for one language. Repull downloads the PDF from `fileUrl` (public
    `https://`, 10 MB max, PDF only — read from the file itself), uploads it to Airbnb and answers `202`
    with `state: \"in_review\"`: Airbnb checks every file (about a minute) before guests see it. Repull
    follows the check and sends `listing.contract.status_changed` with `active`, `failed` or
    `check_timed_out`.

    - **The listing's first file needs `reasons`.** Without them the request is refused before anything
    is sent to Airbnb.
    - **Another language** adds a file; reasons are optional (when sent, they replace the contract's
    reasons).
    - **The same language again** replaces the file: the current one stays live until the new one passes
    the check (`replacesActiveFile: true`).
    - The file must be a blank template: no guest names or other personal information.

    Needs Full access. Send an `Idempotency-Key` to retry safely.

    Guide: https://repull.dev/docs/channels/airbnb/contracts.

    Args:
        id (str):
        locale (str):  Example: en.
        body (UploadAirbnbListingContractBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UploadAirbnbListingContractResponse202
     """


    return sync_detailed(
        id=id,
locale=locale,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: str,
    locale: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadAirbnbListingContractBody,

) -> Response[Error | UploadAirbnbListingContractResponse202]:
    r""" Upload Airbnb listing contract file

     Upload the rental agreement for one language. Repull downloads the PDF from `fileUrl` (public
    `https://`, 10 MB max, PDF only — read from the file itself), uploads it to Airbnb and answers `202`
    with `state: \"in_review\"`: Airbnb checks every file (about a minute) before guests see it. Repull
    follows the check and sends `listing.contract.status_changed` with `active`, `failed` or
    `check_timed_out`.

    - **The listing's first file needs `reasons`.** Without them the request is refused before anything
    is sent to Airbnb.
    - **Another language** adds a file; reasons are optional (when sent, they replace the contract's
    reasons).
    - **The same language again** replaces the file: the current one stays live until the new one passes
    the check (`replacesActiveFile: true`).
    - The file must be a blank template: no guest names or other personal information.

    Needs Full access. Send an `Idempotency-Key` to retry safely.

    Guide: https://repull.dev/docs/channels/airbnb/contracts.

    Args:
        id (str):
        locale (str):  Example: en.
        body (UploadAirbnbListingContractBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UploadAirbnbListingContractResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
locale=locale,
body=body,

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
    body: UploadAirbnbListingContractBody,

) -> Error | UploadAirbnbListingContractResponse202 | None:
    r""" Upload Airbnb listing contract file

     Upload the rental agreement for one language. Repull downloads the PDF from `fileUrl` (public
    `https://`, 10 MB max, PDF only — read from the file itself), uploads it to Airbnb and answers `202`
    with `state: \"in_review\"`: Airbnb checks every file (about a minute) before guests see it. Repull
    follows the check and sends `listing.contract.status_changed` with `active`, `failed` or
    `check_timed_out`.

    - **The listing's first file needs `reasons`.** Without them the request is refused before anything
    is sent to Airbnb.
    - **Another language** adds a file; reasons are optional (when sent, they replace the contract's
    reasons).
    - **The same language again** replaces the file: the current one stays live until the new one passes
    the check (`replacesActiveFile: true`).
    - The file must be a blank template: no guest names or other personal information.

    Needs Full access. Send an `Idempotency-Key` to retry safely.

    Guide: https://repull.dev/docs/channels/airbnb/contracts.

    Args:
        id (str):
        locale (str):  Example: en.
        body (UploadAirbnbListingContractBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UploadAirbnbListingContractResponse202
     """


    return (await asyncio_detailed(
        id=id,
locale=locale,
client=client,
body=body,

    )).parsed
