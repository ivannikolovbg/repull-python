from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_airbnb_checkout_guide_body import UpdateAirbnbCheckoutGuideBody
from ...models.update_airbnb_checkout_guide_response_200 import UpdateAirbnbCheckoutGuideResponse200
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: UpdateAirbnbCheckoutGuideBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/airbnb/listings/{id}/checkout-guide".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateAirbnbCheckoutGuideResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateAirbnbCheckoutGuideResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateAirbnbCheckoutGuideResponse200]:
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
    body: UpdateAirbnbCheckoutGuideBody,

) -> Response[Error | UpdateAirbnbCheckoutGuideResponse200]:
    r""" Update the Airbnb checkout requests

     Set what the guest is asked to do before leaving (`requestsBeforeCheckout`, one text) and the lock-
    up step (`lockUp: { enabled, detail }`) on the Airbnb listing. This is how checkout tasks reach
    Airbnb on its current API, and it needs no extra certification. Tasks such as returning keys, taking
    out the trash or turning things off go in `requestsBeforeCheckout` as text. The answer is what
    Airbnb holds after the write, read back.

    Send only the fields to change; a field you leave out keeps its value. `null` (or `\"\"` for text)
    removes a field — Repull sends Airbnb the value that clears it. Turning lock-up off (`{ \"enabled\":
    false }` or `null`) removes its detail.

    Airbnb allows 300 writes per minute that change the requests during the stay or before checkout,
    shared by every app user. Over it Airbnb rejects the **whole** update — no field in it is saved.
    Repull retries with backoff first; if it still fails you get `429 airbnb_rate_limited` saying so,
    and the same request can be sent again.

    Airbnb reviews the requests text after saving it and never blocks the save: `contentReview` shows
    the result (webhook `listing.content_review.status_changed`).

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbCheckoutGuideBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAirbnbCheckoutGuideResponse200]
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
    body: UpdateAirbnbCheckoutGuideBody,

) -> Error | UpdateAirbnbCheckoutGuideResponse200 | None:
    r""" Update the Airbnb checkout requests

     Set what the guest is asked to do before leaving (`requestsBeforeCheckout`, one text) and the lock-
    up step (`lockUp: { enabled, detail }`) on the Airbnb listing. This is how checkout tasks reach
    Airbnb on its current API, and it needs no extra certification. Tasks such as returning keys, taking
    out the trash or turning things off go in `requestsBeforeCheckout` as text. The answer is what
    Airbnb holds after the write, read back.

    Send only the fields to change; a field you leave out keeps its value. `null` (or `\"\"` for text)
    removes a field — Repull sends Airbnb the value that clears it. Turning lock-up off (`{ \"enabled\":
    false }` or `null`) removes its detail.

    Airbnb allows 300 writes per minute that change the requests during the stay or before checkout,
    shared by every app user. Over it Airbnb rejects the **whole** update — no field in it is saved.
    Repull retries with backoff first; if it still fails you get `429 airbnb_rate_limited` saying so,
    and the same request can be sent again.

    Airbnb reviews the requests text after saving it and never blocks the save: `contentReview` shows
    the result (webhook `listing.content_review.status_changed`).

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbCheckoutGuideBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAirbnbCheckoutGuideResponse200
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
    body: UpdateAirbnbCheckoutGuideBody,

) -> Response[Error | UpdateAirbnbCheckoutGuideResponse200]:
    r""" Update the Airbnb checkout requests

     Set what the guest is asked to do before leaving (`requestsBeforeCheckout`, one text) and the lock-
    up step (`lockUp: { enabled, detail }`) on the Airbnb listing. This is how checkout tasks reach
    Airbnb on its current API, and it needs no extra certification. Tasks such as returning keys, taking
    out the trash or turning things off go in `requestsBeforeCheckout` as text. The answer is what
    Airbnb holds after the write, read back.

    Send only the fields to change; a field you leave out keeps its value. `null` (or `\"\"` for text)
    removes a field — Repull sends Airbnb the value that clears it. Turning lock-up off (`{ \"enabled\":
    false }` or `null`) removes its detail.

    Airbnb allows 300 writes per minute that change the requests during the stay or before checkout,
    shared by every app user. Over it Airbnb rejects the **whole** update — no field in it is saved.
    Repull retries with backoff first; if it still fails you get `429 airbnb_rate_limited` saying so,
    and the same request can be sent again.

    Airbnb reviews the requests text after saving it and never blocks the save: `contentReview` shows
    the result (webhook `listing.content_review.status_changed`).

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbCheckoutGuideBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAirbnbCheckoutGuideResponse200]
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
    body: UpdateAirbnbCheckoutGuideBody,

) -> Error | UpdateAirbnbCheckoutGuideResponse200 | None:
    r""" Update the Airbnb checkout requests

     Set what the guest is asked to do before leaving (`requestsBeforeCheckout`, one text) and the lock-
    up step (`lockUp: { enabled, detail }`) on the Airbnb listing. This is how checkout tasks reach
    Airbnb on its current API, and it needs no extra certification. Tasks such as returning keys, taking
    out the trash or turning things off go in `requestsBeforeCheckout` as text. The answer is what
    Airbnb holds after the write, read back.

    Send only the fields to change; a field you leave out keeps its value. `null` (or `\"\"` for text)
    removes a field — Repull sends Airbnb the value that clears it. Turning lock-up off (`{ \"enabled\":
    false }` or `null`) removes its detail.

    Airbnb allows 300 writes per minute that change the requests during the stay or before checkout,
    shared by every app user. Over it Airbnb rejects the **whole** update — no field in it is saved.
    Repull retries with backoff first; if it still fails you get `429 airbnb_rate_limited` saying so,
    and the same request can be sent again.

    Airbnb reviews the requests text after saving it and never blocks the save: `contentReview` shows
    the result (webhook `listing.content_review.status_changed`).

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbCheckoutGuideBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAirbnbCheckoutGuideResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
