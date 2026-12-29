from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_airbnb_listing_cancellation_body import UpdateAirbnbListingCancellationBody
from ...models.update_airbnb_listing_cancellation_response_200 import UpdateAirbnbListingCancellationResponse200
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: UpdateAirbnbListingCancellationBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/airbnb/listings/{id}/cancellation".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateAirbnbListingCancellationResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateAirbnbListingCancellationResponse200.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateAirbnbListingCancellationResponse200]:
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
    body: UpdateAirbnbListingCancellationBody,

) -> Response[Error | UpdateAirbnbListingCancellationResponse200]:
    r""" Update the Airbnb cancellation policy

     Set any of `shortStayPolicy`, `longStayPolicy`, `nonRefundable` (`{ enabled, discountPercent }`,
    0–30%). The same write as `PUT …/booking-settings` `{ \"cancellation\": … }`; the answer is the
    policy Airbnb holds after it.

    `shortStayPolicy` takes a short name or Airbnb's id: `flexible`, `moderate`, `limited`
    (CANCEL_FIRM_14, Airbnb's Limited), `firm` (CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD, Airbnb's Firm),
    and the deprecated `strict` / `super_strict`. Repull first reads the policies Airbnb lets the
    listing use: any other is `422 invalid_params` with `valid_values` (the eligible ids) and nothing is
    written. Non-refundable (CANCEL_TIERED_PRICING_NON_REFUNDABLE) is the `nonRefundable` option, not a
    `shortStayPolicy`.

    On a listing Airbnb has grouped into a property (`airbnbPropertyId`), the whole cancellation setting
    — both policies and the non-refundable option — is the property's: it is written there and applies
    to **every room** of it (`appliedTo.property`). Only policies the property is eligible for are
    accepted — any other is a `422 invalid_params` with `valid_values`, and nothing is written.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbListingCancellationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAirbnbListingCancellationResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAirbnbListingCancellationBody,

) -> Error | UpdateAirbnbListingCancellationResponse200 | None:
    r""" Update the Airbnb cancellation policy

     Set any of `shortStayPolicy`, `longStayPolicy`, `nonRefundable` (`{ enabled, discountPercent }`,
    0–30%). The same write as `PUT …/booking-settings` `{ \"cancellation\": … }`; the answer is the
    policy Airbnb holds after it.

    `shortStayPolicy` takes a short name or Airbnb's id: `flexible`, `moderate`, `limited`
    (CANCEL_FIRM_14, Airbnb's Limited), `firm` (CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD, Airbnb's Firm),
    and the deprecated `strict` / `super_strict`. Repull first reads the policies Airbnb lets the
    listing use: any other is `422 invalid_params` with `valid_values` (the eligible ids) and nothing is
    written. Non-refundable (CANCEL_TIERED_PRICING_NON_REFUNDABLE) is the `nonRefundable` option, not a
    `shortStayPolicy`.

    On a listing Airbnb has grouped into a property (`airbnbPropertyId`), the whole cancellation setting
    — both policies and the non-refundable option — is the property's: it is written there and applies
    to **every room** of it (`appliedTo.property`). Only policies the property is eligible for are
    accepted — any other is a `422 invalid_params` with `valid_values`, and nothing is written.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbListingCancellationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAirbnbListingCancellationResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAirbnbListingCancellationBody,

) -> Response[Error | UpdateAirbnbListingCancellationResponse200]:
    r""" Update the Airbnb cancellation policy

     Set any of `shortStayPolicy`, `longStayPolicy`, `nonRefundable` (`{ enabled, discountPercent }`,
    0–30%). The same write as `PUT …/booking-settings` `{ \"cancellation\": … }`; the answer is the
    policy Airbnb holds after it.

    `shortStayPolicy` takes a short name or Airbnb's id: `flexible`, `moderate`, `limited`
    (CANCEL_FIRM_14, Airbnb's Limited), `firm` (CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD, Airbnb's Firm),
    and the deprecated `strict` / `super_strict`. Repull first reads the policies Airbnb lets the
    listing use: any other is `422 invalid_params` with `valid_values` (the eligible ids) and nothing is
    written. Non-refundable (CANCEL_TIERED_PRICING_NON_REFUNDABLE) is the `nonRefundable` option, not a
    `shortStayPolicy`.

    On a listing Airbnb has grouped into a property (`airbnbPropertyId`), the whole cancellation setting
    — both policies and the non-refundable option — is the property's: it is written there and applies
    to **every room** of it (`appliedTo.property`). Only policies the property is eligible for are
    accepted — any other is a `422 invalid_params` with `valid_values`, and nothing is written.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbListingCancellationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAirbnbListingCancellationResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAirbnbListingCancellationBody,

) -> Error | UpdateAirbnbListingCancellationResponse200 | None:
    r""" Update the Airbnb cancellation policy

     Set any of `shortStayPolicy`, `longStayPolicy`, `nonRefundable` (`{ enabled, discountPercent }`,
    0–30%). The same write as `PUT …/booking-settings` `{ \"cancellation\": … }`; the answer is the
    policy Airbnb holds after it.

    `shortStayPolicy` takes a short name or Airbnb's id: `flexible`, `moderate`, `limited`
    (CANCEL_FIRM_14, Airbnb's Limited), `firm` (CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD, Airbnb's Firm),
    and the deprecated `strict` / `super_strict`. Repull first reads the policies Airbnb lets the
    listing use: any other is `422 invalid_params` with `valid_values` (the eligible ids) and nothing is
    written. Non-refundable (CANCEL_TIERED_PRICING_NON_REFUNDABLE) is the `nonRefundable` option, not a
    `shortStayPolicy`.

    On a listing Airbnb has grouped into a property (`airbnbPropertyId`), the whole cancellation setting
    — both policies and the non-refundable option — is the property's: it is written there and applies
    to **every room** of it (`appliedTo.property`). Only policies the property is eligible for are
    accepted — any other is a `422 invalid_params` with `valid_values`, and nothing is written.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbListingCancellationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAirbnbListingCancellationResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
