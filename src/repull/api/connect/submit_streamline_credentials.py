from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.submit_streamline_credentials_body import SubmitStreamlineCredentialsBody
from ...models.submit_streamline_credentials_response_200 import SubmitStreamlineCredentialsResponse200
from typing import cast



def _get_kwargs(
    *,
    body: SubmitStreamlineCredentialsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/connect/streamline/credentials",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SubmitStreamlineCredentialsResponse200 | None:
    if response.status_code == 200:
        response_200 = SubmitStreamlineCredentialsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SubmitStreamlineCredentialsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubmitStreamlineCredentialsBody,

) -> Response[Error | SubmitStreamlineCredentialsResponse200]:
    """ Submit Streamline VRS credentials for a Connect session

     Completes a credentials-pattern connection for Streamline VRS (Partner OLB) with the property
    manager's Streamline token pair and the distributor code they created for Repull.

    **Before connecting.** The property manager finishes Streamline's onboarding wizard for Repull,
    which opts their units in to Repull and makes Streamline email them a **token key** and **token
    secret**. They also create a **distributor code** for Repull in Streamline → Distribution Manager →
    Distributors. `advertiserId` is only needed when Repull asks for it.

    **What syncs.** Units opted in to Repull become listings (with descriptions, photos, amenities,
    rooms, house rules, fees and taxes) with their availability, rates and stay rules. Reservations are
    the bookings made through Repull's distributor code. Quotes come live from Streamline. Creating
    bookings in Streamline through Repull is not switched on yet; Streamline's API has no change or
    cancel, and no guest messaging.

    **Tokens.** A Streamline token pair lasts 90 days; Repull renews it before it expires. A token
    renewed or revoked outside Repull stops working — connect again with the new pair.

    The credentials are validated against Streamline before anything is stored, so a refused token
    returns `invalid_credentials` rather than creating a dead connection. On success only the credential
    fields below (plus the resolved `advertiserId` and the token's expiry date) are stored, and the
    first sync of listings and reservations is queued.

    Reconnecting replaces the stored credentials on the workspace's existing Streamline connection — the
    `pmsConnectionId` stays the same.

    No API key required when called with a `sessionId` — the session is the capability token.

    Args:
        body (SubmitStreamlineCredentialsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubmitStreamlineCredentialsResponse200]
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
    body: SubmitStreamlineCredentialsBody,

) -> Error | SubmitStreamlineCredentialsResponse200 | None:
    """ Submit Streamline VRS credentials for a Connect session

     Completes a credentials-pattern connection for Streamline VRS (Partner OLB) with the property
    manager's Streamline token pair and the distributor code they created for Repull.

    **Before connecting.** The property manager finishes Streamline's onboarding wizard for Repull,
    which opts their units in to Repull and makes Streamline email them a **token key** and **token
    secret**. They also create a **distributor code** for Repull in Streamline → Distribution Manager →
    Distributors. `advertiserId` is only needed when Repull asks for it.

    **What syncs.** Units opted in to Repull become listings (with descriptions, photos, amenities,
    rooms, house rules, fees and taxes) with their availability, rates and stay rules. Reservations are
    the bookings made through Repull's distributor code. Quotes come live from Streamline. Creating
    bookings in Streamline through Repull is not switched on yet; Streamline's API has no change or
    cancel, and no guest messaging.

    **Tokens.** A Streamline token pair lasts 90 days; Repull renews it before it expires. A token
    renewed or revoked outside Repull stops working — connect again with the new pair.

    The credentials are validated against Streamline before anything is stored, so a refused token
    returns `invalid_credentials` rather than creating a dead connection. On success only the credential
    fields below (plus the resolved `advertiserId` and the token's expiry date) are stored, and the
    first sync of listings and reservations is queued.

    Reconnecting replaces the stored credentials on the workspace's existing Streamline connection — the
    `pmsConnectionId` stays the same.

    No API key required when called with a `sessionId` — the session is the capability token.

    Args:
        body (SubmitStreamlineCredentialsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubmitStreamlineCredentialsResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubmitStreamlineCredentialsBody,

) -> Response[Error | SubmitStreamlineCredentialsResponse200]:
    """ Submit Streamline VRS credentials for a Connect session

     Completes a credentials-pattern connection for Streamline VRS (Partner OLB) with the property
    manager's Streamline token pair and the distributor code they created for Repull.

    **Before connecting.** The property manager finishes Streamline's onboarding wizard for Repull,
    which opts their units in to Repull and makes Streamline email them a **token key** and **token
    secret**. They also create a **distributor code** for Repull in Streamline → Distribution Manager →
    Distributors. `advertiserId` is only needed when Repull asks for it.

    **What syncs.** Units opted in to Repull become listings (with descriptions, photos, amenities,
    rooms, house rules, fees and taxes) with their availability, rates and stay rules. Reservations are
    the bookings made through Repull's distributor code. Quotes come live from Streamline. Creating
    bookings in Streamline through Repull is not switched on yet; Streamline's API has no change or
    cancel, and no guest messaging.

    **Tokens.** A Streamline token pair lasts 90 days; Repull renews it before it expires. A token
    renewed or revoked outside Repull stops working — connect again with the new pair.

    The credentials are validated against Streamline before anything is stored, so a refused token
    returns `invalid_credentials` rather than creating a dead connection. On success only the credential
    fields below (plus the resolved `advertiserId` and the token's expiry date) are stored, and the
    first sync of listings and reservations is queued.

    Reconnecting replaces the stored credentials on the workspace's existing Streamline connection — the
    `pmsConnectionId` stays the same.

    No API key required when called with a `sessionId` — the session is the capability token.

    Args:
        body (SubmitStreamlineCredentialsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubmitStreamlineCredentialsResponse200]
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
    body: SubmitStreamlineCredentialsBody,

) -> Error | SubmitStreamlineCredentialsResponse200 | None:
    """ Submit Streamline VRS credentials for a Connect session

     Completes a credentials-pattern connection for Streamline VRS (Partner OLB) with the property
    manager's Streamline token pair and the distributor code they created for Repull.

    **Before connecting.** The property manager finishes Streamline's onboarding wizard for Repull,
    which opts their units in to Repull and makes Streamline email them a **token key** and **token
    secret**. They also create a **distributor code** for Repull in Streamline → Distribution Manager →
    Distributors. `advertiserId` is only needed when Repull asks for it.

    **What syncs.** Units opted in to Repull become listings (with descriptions, photos, amenities,
    rooms, house rules, fees and taxes) with their availability, rates and stay rules. Reservations are
    the bookings made through Repull's distributor code. Quotes come live from Streamline. Creating
    bookings in Streamline through Repull is not switched on yet; Streamline's API has no change or
    cancel, and no guest messaging.

    **Tokens.** A Streamline token pair lasts 90 days; Repull renews it before it expires. A token
    renewed or revoked outside Repull stops working — connect again with the new pair.

    The credentials are validated against Streamline before anything is stored, so a refused token
    returns `invalid_credentials` rather than creating a dead connection. On success only the credential
    fields below (plus the resolved `advertiserId` and the token's expiry date) are stored, and the
    first sync of listings and reservations is queued.

    Reconnecting replaces the stored credentials on the workspace's existing Streamline connection — the
    `pmsConnectionId` stays the same.

    No API key required when called with a `sessionId` — the session is the capability token.

    Args:
        body (SubmitStreamlineCredentialsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubmitStreamlineCredentialsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
