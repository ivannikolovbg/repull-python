from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_guest_response_200 import GetGuestResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    x_schema: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_schema, Unset):
        headers["X-Schema"] = x_schema



    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/guests/{id}".format(id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetGuestResponse200 | None:
    if response.status_code == 200:
        response_200 = GetGuestResponse200.from_dict(response.json())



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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetGuestResponse200]:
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
    x_schema: str | Unset = UNSET,

) -> Response[Error | GetGuestResponse200]:
    """ Get guest profile

     Returns the full guest profile — base list-row fields plus contacts, flags, notes, risk metadata,
    and reservation aggregates.

    **Inactive listings:** a guest whose every reservation is on an inactive listing returns `403
    listing_inactive` naming those listings (the guest is kept, so this is not a 404). Otherwise the
    reservation aggregates exclude reservations on inactive listings. A guest with no reservations is
    always readable.

    Args:
        id (int):
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetGuestResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
x_schema=x_schema,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_schema: str | Unset = UNSET,

) -> Error | GetGuestResponse200 | None:
    """ Get guest profile

     Returns the full guest profile — base list-row fields plus contacts, flags, notes, risk metadata,
    and reservation aggregates.

    **Inactive listings:** a guest whose every reservation is on an inactive listing returns `403
    listing_inactive` naming those listings (the guest is kept, so this is not a 404). Otherwise the
    reservation aggregates exclude reservations on inactive listings. A guest with no reservations is
    always readable.

    Args:
        id (int):
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetGuestResponse200
     """


    return sync_detailed(
        id=id,
client=client,
x_schema=x_schema,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_schema: str | Unset = UNSET,

) -> Response[Error | GetGuestResponse200]:
    """ Get guest profile

     Returns the full guest profile — base list-row fields plus contacts, flags, notes, risk metadata,
    and reservation aggregates.

    **Inactive listings:** a guest whose every reservation is on an inactive listing returns `403
    listing_inactive` naming those listings (the guest is kept, so this is not a 404). Otherwise the
    reservation aggregates exclude reservations on inactive listings. A guest with no reservations is
    always readable.

    Args:
        id (int):
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetGuestResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
x_schema=x_schema,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_schema: str | Unset = UNSET,

) -> Error | GetGuestResponse200 | None:
    """ Get guest profile

     Returns the full guest profile — base list-row fields plus contacts, flags, notes, risk metadata,
    and reservation aggregates.

    **Inactive listings:** a guest whose every reservation is on an inactive listing returns `403
    listing_inactive` naming those listings (the guest is kept, so this is not a 404). Otherwise the
    reservation aggregates exclude reservations on inactive listings. A guest with no reservations is
    always readable.

    Args:
        id (int):
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetGuestResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
x_schema=x_schema,

    )).parsed
