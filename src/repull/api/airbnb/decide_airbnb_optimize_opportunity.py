from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.airbnb_optimize_decision_request import AirbnbOptimizeDecisionRequest
from ...models.airbnb_optimize_decision_response import AirbnbOptimizeDecisionResponse
from ...models.error import Error
from typing import cast



def _get_kwargs(
    id: int,
    opportunity_id: str,
    *,
    body: AirbnbOptimizeDecisionRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/airbnb/listings/{id}/optimize/{opportunity_id}".format(id=quote(str(id), safe=""),opportunity_id=quote(str(opportunity_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AirbnbOptimizeDecisionResponse | Any | Error | None:
    if response.status_code == 200:
        response_200 = AirbnbOptimizeDecisionResponse.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = AirbnbOptimizeDecisionResponse.from_dict(response.json())



        return response_202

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AirbnbOptimizeDecisionResponse | Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    opportunity_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbOptimizeDecisionRequest,

) -> Response[AirbnbOptimizeDecisionResponse | Any | Error]:
    """ Opt in or out of an Optimize for Airbnb opportunity

     Opt one Optimize for Airbnb opportunity in (`activated: true`) or out (`activated: false`).

    **Opt-in:** Repull checks every stay night. Nights that are free are sent to Airbnb and held for
    Airbnb: while the booking period runs they are closed on every other connected channel, and when it
    ends the ones still free reopen. Booked, blocked or excluded nights are not held and come back in
    `declinedNights` with a reason. Pass `exclusions` (date ranges inside `stayPeriod`) to keep some
    nights open on your other channels.

    **Opt-out:** possible at any time; the holds are released and the free nights reopen at once.

    Answers `202` with a `warning` when Airbnb has the opt-in but the nights are not closed on every
    other channel yet — Repull keeps trying every hour (see `holds[].channels[].state`).

    Errors: `404 optimize_opportunity_not_found`, `404 optimize_no_airbnb_link`, `409
    optimize_opportunity_gone`, `409 optimize_booking_period_over`, `409 optimize_not_enabled` (Airbnb
    has not switched the feature on for this Airbnb account yet), `409 optimize_read_only_connection`,
    `422 optimize_invalid_exclusions`, `422 optimize_no_candidate_nights` (with `error.declinedNights`),
    `502 optimize_airbnb_failed`, `502 optimize_holds_failed` (the opt-in was withdrawn on Airbnb;
    retry).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        id (int):
        opportunity_id (str):
        body (AirbnbOptimizeDecisionRequest):  Example: {'activated': True, 'exclusions':
            [{'start': '2026-09-12', 'end': '2026-09-13'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbOptimizeDecisionResponse | Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
opportunity_id=opportunity_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    opportunity_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbOptimizeDecisionRequest,

) -> AirbnbOptimizeDecisionResponse | Any | Error | None:
    """ Opt in or out of an Optimize for Airbnb opportunity

     Opt one Optimize for Airbnb opportunity in (`activated: true`) or out (`activated: false`).

    **Opt-in:** Repull checks every stay night. Nights that are free are sent to Airbnb and held for
    Airbnb: while the booking period runs they are closed on every other connected channel, and when it
    ends the ones still free reopen. Booked, blocked or excluded nights are not held and come back in
    `declinedNights` with a reason. Pass `exclusions` (date ranges inside `stayPeriod`) to keep some
    nights open on your other channels.

    **Opt-out:** possible at any time; the holds are released and the free nights reopen at once.

    Answers `202` with a `warning` when Airbnb has the opt-in but the nights are not closed on every
    other channel yet — Repull keeps trying every hour (see `holds[].channels[].state`).

    Errors: `404 optimize_opportunity_not_found`, `404 optimize_no_airbnb_link`, `409
    optimize_opportunity_gone`, `409 optimize_booking_period_over`, `409 optimize_not_enabled` (Airbnb
    has not switched the feature on for this Airbnb account yet), `409 optimize_read_only_connection`,
    `422 optimize_invalid_exclusions`, `422 optimize_no_candidate_nights` (with `error.declinedNights`),
    `502 optimize_airbnb_failed`, `502 optimize_holds_failed` (the opt-in was withdrawn on Airbnb;
    retry).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        id (int):
        opportunity_id (str):
        body (AirbnbOptimizeDecisionRequest):  Example: {'activated': True, 'exclusions':
            [{'start': '2026-09-12', 'end': '2026-09-13'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbOptimizeDecisionResponse | Any | Error
     """


    return sync_detailed(
        id=id,
opportunity_id=opportunity_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: int,
    opportunity_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbOptimizeDecisionRequest,

) -> Response[AirbnbOptimizeDecisionResponse | Any | Error]:
    """ Opt in or out of an Optimize for Airbnb opportunity

     Opt one Optimize for Airbnb opportunity in (`activated: true`) or out (`activated: false`).

    **Opt-in:** Repull checks every stay night. Nights that are free are sent to Airbnb and held for
    Airbnb: while the booking period runs they are closed on every other connected channel, and when it
    ends the ones still free reopen. Booked, blocked or excluded nights are not held and come back in
    `declinedNights` with a reason. Pass `exclusions` (date ranges inside `stayPeriod`) to keep some
    nights open on your other channels.

    **Opt-out:** possible at any time; the holds are released and the free nights reopen at once.

    Answers `202` with a `warning` when Airbnb has the opt-in but the nights are not closed on every
    other channel yet — Repull keeps trying every hour (see `holds[].channels[].state`).

    Errors: `404 optimize_opportunity_not_found`, `404 optimize_no_airbnb_link`, `409
    optimize_opportunity_gone`, `409 optimize_booking_period_over`, `409 optimize_not_enabled` (Airbnb
    has not switched the feature on for this Airbnb account yet), `409 optimize_read_only_connection`,
    `422 optimize_invalid_exclusions`, `422 optimize_no_candidate_nights` (with `error.declinedNights`),
    `502 optimize_airbnb_failed`, `502 optimize_holds_failed` (the opt-in was withdrawn on Airbnb;
    retry).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        id (int):
        opportunity_id (str):
        body (AirbnbOptimizeDecisionRequest):  Example: {'activated': True, 'exclusions':
            [{'start': '2026-09-12', 'end': '2026-09-13'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbOptimizeDecisionResponse | Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
opportunity_id=opportunity_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    opportunity_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbOptimizeDecisionRequest,

) -> AirbnbOptimizeDecisionResponse | Any | Error | None:
    """ Opt in or out of an Optimize for Airbnb opportunity

     Opt one Optimize for Airbnb opportunity in (`activated: true`) or out (`activated: false`).

    **Opt-in:** Repull checks every stay night. Nights that are free are sent to Airbnb and held for
    Airbnb: while the booking period runs they are closed on every other connected channel, and when it
    ends the ones still free reopen. Booked, blocked or excluded nights are not held and come back in
    `declinedNights` with a reason. Pass `exclusions` (date ranges inside `stayPeriod`) to keep some
    nights open on your other channels.

    **Opt-out:** possible at any time; the holds are released and the free nights reopen at once.

    Answers `202` with a `warning` when Airbnb has the opt-in but the nights are not closed on every
    other channel yet — Repull keeps trying every hour (see `holds[].channels[].state`).

    Errors: `404 optimize_opportunity_not_found`, `404 optimize_no_airbnb_link`, `409
    optimize_opportunity_gone`, `409 optimize_booking_period_over`, `409 optimize_not_enabled` (Airbnb
    has not switched the feature on for this Airbnb account yet), `409 optimize_read_only_connection`,
    `422 optimize_invalid_exclusions`, `422 optimize_no_candidate_nights` (with `error.declinedNights`),
    `502 optimize_airbnb_failed`, `502 optimize_holds_failed` (the opt-in was withdrawn on Airbnb;
    retry).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        id (int):
        opportunity_id (str):
        body (AirbnbOptimizeDecisionRequest):  Example: {'activated': True, 'exclusions':
            [{'start': '2026-09-12', 'end': '2026-09-13'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbOptimizeDecisionResponse | Any | Error
     """


    return (await asyncio_detailed(
        id=id,
opportunity_id=opportunity_id,
client=client,
body=body,

    )).parsed
