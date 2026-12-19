from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reply_to_review_body import ReplyToReviewBody
from ...models.reply_to_review_response_201 import ReplyToReviewResponse201
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: ReplyToReviewBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/reviews/{id}/reply".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ReplyToReviewResponse201 | None:
    if response.status_code == 201:
        response_201 = ReplyToReviewResponse201.from_dict(response.json())



        return response_201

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ReplyToReviewResponse201]:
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
    body: ReplyToReviewBody,

) -> Response[Error | ReplyToReviewResponse201]:
    r""" Reply to a review on any channel

     Resolves the review, reads its channel and dispatches the reply. Channel-neutral: you do not need to
    know where the review came from.

    Replies work on Airbnb, Booking.com, VRBO and Expedia. Each channel accepts one reply per review
    (VRBO: a second is `409 already_replied`; a review VRBO no longer takes a response to is `409
    reply_not_allowed`). On VRBO the response is signed with a name — the connected account's host name,
    or `name` if you send it. On Expedia the reply is posted through the connected Partner Central login
    as a job: the answer is `201` with `status: \"queued\"` and the job's `jobId`, and the reply appears
    on the review (`response` on `GET /v1/reviews/{id}`) after the next sync. Expedia refusing it is
    `422 invalid_params`; Partner Central not completing it is `502 expedia_error`. A review from a
    channel without a reply API returns `422 unsupported_channel` naming the channels that do work.

    **Reviews read from a PMS** (`pms` set on the review — Guesty, Hostaway, Hospitable, …) are answered
    through that PMS. Guesty and Hospitable reply on Airbnb and Booking.com reviews; Hospitable takes
    one response per review while the channel's window is open, and refuses otherwise with `422
    pms_rejected` carrying its reason. A PMS whose API has no reply returns `422 pms_write_unsupported`
    naming it (Hostaway today); `GET /v1/connect/{provider}` → `capabilities.pms.reviews.reply` says so
    beforehand. A revoked PMS connection is `403 connection_reauth_required`.

    **Booking.com moderates replies.** Every reply is checked by Booking.com before guests see it. The
    answer (and `GET /v1/reviews/{id}` from then on) carries `response` as Booking.com holds it and
    `replyStatus`: `pending` (awaiting Booking.com's approval), `published` (approved) or `rejected`.
    Repull reads the review back from Booking.com right after the reply is sent, and the review sync
    keeps `replyStatus` current — no webhook needed. Before sending, Repull reads what Booking.com
    holds: a review that already has a reply (sent through Repull or straight on the Extranet) is `409
    already_replied` carrying that reply, `replyStatus` and `replyStatusAt`; a review with a score but
    no written comment is `422 reply_not_allowed` (Booking.com takes no reply to it). When Booking.com
    **rejected** the reply, send the edited text with this same call: Repull sends it as an edit through
    the property's Booking.com Extranet login (Booking.com's Reviews API cannot change a reply), and the
    review goes back to `pending`. Without an Extranet login for the property the edit is `409
    reply_edit_unavailable` — edit it in the Booking.com Extranet. Booking.com shows no reason per
    rejected reply, only its reply guidelines. Booking.com refusing the reply as sent is `422
    booking_rejected` with Booking.com's own reason in `message` (resending the same text is refused
    again); Booking.com not completing the request (an outage or timeout on their side) is `502
    booking_error` — retry with backoff.

    To review a guest (Airbnb, Vrbo and Expedia), use `POST /v1/reviews/{id}/guest-review`.

    **Inactive listings:** a review of an inactive listing returns `403 listing_inactive` and no reply
    reaches the channel. Activate the listing first.

    Args:
        id (int):
        body (ReplyToReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplyToReviewResponse201]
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
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ReplyToReviewBody,

) -> Error | ReplyToReviewResponse201 | None:
    r""" Reply to a review on any channel

     Resolves the review, reads its channel and dispatches the reply. Channel-neutral: you do not need to
    know where the review came from.

    Replies work on Airbnb, Booking.com, VRBO and Expedia. Each channel accepts one reply per review
    (VRBO: a second is `409 already_replied`; a review VRBO no longer takes a response to is `409
    reply_not_allowed`). On VRBO the response is signed with a name — the connected account's host name,
    or `name` if you send it. On Expedia the reply is posted through the connected Partner Central login
    as a job: the answer is `201` with `status: \"queued\"` and the job's `jobId`, and the reply appears
    on the review (`response` on `GET /v1/reviews/{id}`) after the next sync. Expedia refusing it is
    `422 invalid_params`; Partner Central not completing it is `502 expedia_error`. A review from a
    channel without a reply API returns `422 unsupported_channel` naming the channels that do work.

    **Reviews read from a PMS** (`pms` set on the review — Guesty, Hostaway, Hospitable, …) are answered
    through that PMS. Guesty and Hospitable reply on Airbnb and Booking.com reviews; Hospitable takes
    one response per review while the channel's window is open, and refuses otherwise with `422
    pms_rejected` carrying its reason. A PMS whose API has no reply returns `422 pms_write_unsupported`
    naming it (Hostaway today); `GET /v1/connect/{provider}` → `capabilities.pms.reviews.reply` says so
    beforehand. A revoked PMS connection is `403 connection_reauth_required`.

    **Booking.com moderates replies.** Every reply is checked by Booking.com before guests see it. The
    answer (and `GET /v1/reviews/{id}` from then on) carries `response` as Booking.com holds it and
    `replyStatus`: `pending` (awaiting Booking.com's approval), `published` (approved) or `rejected`.
    Repull reads the review back from Booking.com right after the reply is sent, and the review sync
    keeps `replyStatus` current — no webhook needed. Before sending, Repull reads what Booking.com
    holds: a review that already has a reply (sent through Repull or straight on the Extranet) is `409
    already_replied` carrying that reply, `replyStatus` and `replyStatusAt`; a review with a score but
    no written comment is `422 reply_not_allowed` (Booking.com takes no reply to it). When Booking.com
    **rejected** the reply, send the edited text with this same call: Repull sends it as an edit through
    the property's Booking.com Extranet login (Booking.com's Reviews API cannot change a reply), and the
    review goes back to `pending`. Without an Extranet login for the property the edit is `409
    reply_edit_unavailable` — edit it in the Booking.com Extranet. Booking.com shows no reason per
    rejected reply, only its reply guidelines. Booking.com refusing the reply as sent is `422
    booking_rejected` with Booking.com's own reason in `message` (resending the same text is refused
    again); Booking.com not completing the request (an outage or timeout on their side) is `502
    booking_error` — retry with backoff.

    To review a guest (Airbnb, Vrbo and Expedia), use `POST /v1/reviews/{id}/guest-review`.

    **Inactive listings:** a review of an inactive listing returns `403 listing_inactive` and no reply
    reaches the channel. Activate the listing first.

    Args:
        id (int):
        body (ReplyToReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplyToReviewResponse201
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ReplyToReviewBody,

) -> Response[Error | ReplyToReviewResponse201]:
    r""" Reply to a review on any channel

     Resolves the review, reads its channel and dispatches the reply. Channel-neutral: you do not need to
    know where the review came from.

    Replies work on Airbnb, Booking.com, VRBO and Expedia. Each channel accepts one reply per review
    (VRBO: a second is `409 already_replied`; a review VRBO no longer takes a response to is `409
    reply_not_allowed`). On VRBO the response is signed with a name — the connected account's host name,
    or `name` if you send it. On Expedia the reply is posted through the connected Partner Central login
    as a job: the answer is `201` with `status: \"queued\"` and the job's `jobId`, and the reply appears
    on the review (`response` on `GET /v1/reviews/{id}`) after the next sync. Expedia refusing it is
    `422 invalid_params`; Partner Central not completing it is `502 expedia_error`. A review from a
    channel without a reply API returns `422 unsupported_channel` naming the channels that do work.

    **Reviews read from a PMS** (`pms` set on the review — Guesty, Hostaway, Hospitable, …) are answered
    through that PMS. Guesty and Hospitable reply on Airbnb and Booking.com reviews; Hospitable takes
    one response per review while the channel's window is open, and refuses otherwise with `422
    pms_rejected` carrying its reason. A PMS whose API has no reply returns `422 pms_write_unsupported`
    naming it (Hostaway today); `GET /v1/connect/{provider}` → `capabilities.pms.reviews.reply` says so
    beforehand. A revoked PMS connection is `403 connection_reauth_required`.

    **Booking.com moderates replies.** Every reply is checked by Booking.com before guests see it. The
    answer (and `GET /v1/reviews/{id}` from then on) carries `response` as Booking.com holds it and
    `replyStatus`: `pending` (awaiting Booking.com's approval), `published` (approved) or `rejected`.
    Repull reads the review back from Booking.com right after the reply is sent, and the review sync
    keeps `replyStatus` current — no webhook needed. Before sending, Repull reads what Booking.com
    holds: a review that already has a reply (sent through Repull or straight on the Extranet) is `409
    already_replied` carrying that reply, `replyStatus` and `replyStatusAt`; a review with a score but
    no written comment is `422 reply_not_allowed` (Booking.com takes no reply to it). When Booking.com
    **rejected** the reply, send the edited text with this same call: Repull sends it as an edit through
    the property's Booking.com Extranet login (Booking.com's Reviews API cannot change a reply), and the
    review goes back to `pending`. Without an Extranet login for the property the edit is `409
    reply_edit_unavailable` — edit it in the Booking.com Extranet. Booking.com shows no reason per
    rejected reply, only its reply guidelines. Booking.com refusing the reply as sent is `422
    booking_rejected` with Booking.com's own reason in `message` (resending the same text is refused
    again); Booking.com not completing the request (an outage or timeout on their side) is `502
    booking_error` — retry with backoff.

    To review a guest (Airbnb, Vrbo and Expedia), use `POST /v1/reviews/{id}/guest-review`.

    **Inactive listings:** a review of an inactive listing returns `403 listing_inactive` and no reply
    reaches the channel. Activate the listing first.

    Args:
        id (int):
        body (ReplyToReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplyToReviewResponse201]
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
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ReplyToReviewBody,

) -> Error | ReplyToReviewResponse201 | None:
    r""" Reply to a review on any channel

     Resolves the review, reads its channel and dispatches the reply. Channel-neutral: you do not need to
    know where the review came from.

    Replies work on Airbnb, Booking.com, VRBO and Expedia. Each channel accepts one reply per review
    (VRBO: a second is `409 already_replied`; a review VRBO no longer takes a response to is `409
    reply_not_allowed`). On VRBO the response is signed with a name — the connected account's host name,
    or `name` if you send it. On Expedia the reply is posted through the connected Partner Central login
    as a job: the answer is `201` with `status: \"queued\"` and the job's `jobId`, and the reply appears
    on the review (`response` on `GET /v1/reviews/{id}`) after the next sync. Expedia refusing it is
    `422 invalid_params`; Partner Central not completing it is `502 expedia_error`. A review from a
    channel without a reply API returns `422 unsupported_channel` naming the channels that do work.

    **Reviews read from a PMS** (`pms` set on the review — Guesty, Hostaway, Hospitable, …) are answered
    through that PMS. Guesty and Hospitable reply on Airbnb and Booking.com reviews; Hospitable takes
    one response per review while the channel's window is open, and refuses otherwise with `422
    pms_rejected` carrying its reason. A PMS whose API has no reply returns `422 pms_write_unsupported`
    naming it (Hostaway today); `GET /v1/connect/{provider}` → `capabilities.pms.reviews.reply` says so
    beforehand. A revoked PMS connection is `403 connection_reauth_required`.

    **Booking.com moderates replies.** Every reply is checked by Booking.com before guests see it. The
    answer (and `GET /v1/reviews/{id}` from then on) carries `response` as Booking.com holds it and
    `replyStatus`: `pending` (awaiting Booking.com's approval), `published` (approved) or `rejected`.
    Repull reads the review back from Booking.com right after the reply is sent, and the review sync
    keeps `replyStatus` current — no webhook needed. Before sending, Repull reads what Booking.com
    holds: a review that already has a reply (sent through Repull or straight on the Extranet) is `409
    already_replied` carrying that reply, `replyStatus` and `replyStatusAt`; a review with a score but
    no written comment is `422 reply_not_allowed` (Booking.com takes no reply to it). When Booking.com
    **rejected** the reply, send the edited text with this same call: Repull sends it as an edit through
    the property's Booking.com Extranet login (Booking.com's Reviews API cannot change a reply), and the
    review goes back to `pending`. Without an Extranet login for the property the edit is `409
    reply_edit_unavailable` — edit it in the Booking.com Extranet. Booking.com shows no reason per
    rejected reply, only its reply guidelines. Booking.com refusing the reply as sent is `422
    booking_rejected` with Booking.com's own reason in `message` (resending the same text is refused
    again); Booking.com not completing the request (an outage or timeout on their side) is `502
    booking_error` — retry with backoff.

    To review a guest (Airbnb, Vrbo and Expedia), use `POST /v1/reviews/{id}/guest-review`.

    **Inactive listings:** a review of an inactive listing returns `403 listing_inactive` and no reply
    reaches the channel. Activate the listing first.

    Args:
        id (int):
        body (ReplyToReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplyToReviewResponse201
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
