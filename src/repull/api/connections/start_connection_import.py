from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.start_connection_import_body import StartConnectionImportBody
from ...models.start_connection_import_response_200 import StartConnectionImportResponse200
from ...models.start_connection_import_response_202 import StartConnectionImportResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: StartConnectionImportBody | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/connections/{id}/imports".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | StartConnectionImportResponse200 | StartConnectionImportResponse202 | None:
    if response.status_code == 200:
        response_200 = StartConnectionImportResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = StartConnectionImportResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | StartConnectionImportResponse200 | StartConnectionImportResponse202]:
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
    body: StartConnectionImportBody | Unset = UNSET,

) -> Response[Error | StartConnectionImportResponse200 | StartConnectionImportResponse202]:
    r""" Start or resume an import of a connection

     Start an import of a connected account now. Airbnb and PMS connections (Hostaway, Guesty, Smoobu,
    Tokeet, Cloudbeds, Mews, Lodgify, OwnerRez, Hospitable and the other PMSs Repull connects) take two
    scopes:

    **`full`** — the import that runs when an account is first connected, again. Airbnb: listings with
    their calendars (pricing and availability), reservations, then payouts, reviews and conversations.
    PMS: listings, reservations and calendars. For an account that has never fully imported, e.g. a
    first import that never started or stalled. Returns `409 conflict` once the account has been fully
    imported (everything keeps syncing on its own after that).

    **`listings`** — picks up listings you've added on Airbnb or in your PMS since you connected. Re-
    reads the connected account's listings now: a new property comes in as a new listing, together with
    its calendar (pricing and availability), and existing listings are refreshed. On an Airbnb full-
    access connection Repull is the source of your calendars, so for listings already in Repull the
    nights Repull holds are kept as they are and only the nights it is missing are filled in from Airbnb
    (for example, the calendar of a listing that was connected while unlisted on Airbnb); on read-only
    and messaging connections calendars are re-read from Airbnb. On a PMS connection, when new
    properties come in, their reservations are imported too. Nothing else is re-imported. The same
    import runs on its own once a day for every connected Airbnb and PMS account (on a PMS, new
    properties only), and when an Airbnb host reconnects. A booking on a PMS property Repull has not
    imported yet also brings that property in at once.

    With no body, Repull chooses: `full` for an account that has never fully imported, `listings`
    otherwise.

    New listings obey your plan's active-listing limit: past it they arrive inactive (not billed) and
    you can activate them with `PATCH /v1/listings/{id}`; on Airbnb an unlisted property also arrives
    inactive. Activating a listing imports anything it is missing, including its calendar. Existing
    listings keep their status.

    Every scope runs in the background (`202`) and is recorded like any other import: follow it on `GET
    /v1/connections/{id}/imports` (`importId`, when returned, is its id there) or wait for
    `account.import.completed`. An import no worker picks up within 10 minutes ends `failed` with reason
    `did_not_start` (and `account.import.failed`); call this again. A new request also replaces such an
    import itself (`replacedImportId`).

    Airbnb and PMS: returns `409 conflict` while an import of the account is already running, and `409
    connection_reauth_required` when the account is disconnected.

    **Booking.com Extranet, Vrbo and Expedia: resume an import.** For a `booking_extranet`, `vrbo` or
    `expedia` connection this resumes the account's unfinished import, or starts one when none has run.
    The host does not sign in again and no new invite is needed. It is idempotent, so it is safe to call
    from a button or a retry loop:

    - `202`, `status: \"queued\"`: the last import stopped (it completed `partial`, `failed`, or made no
    progress for an hour) or none ran, and the import is running again. `importId` is the run (the same
    id as the stalled run when it was resumed in place), and `replacedImportId` is the earlier run it
    takes over from.
    - `200`, `status: \"running\"`: an import is running and progressing. Nothing new was started;
    `importId` is that run.
    - `200`, `status: \"up_to_date\"`: the latest import finished in full. There is nothing to resume.
    - `409 connection_reauth_required`: the login is signed out, so only the host can fix it. Send them
    to the connection's `fixUrl` on `GET /v1/connect`. When Booking.com refuses the Extranet user's
    sign-in, the error also carries that link as `fixUrl`, and the connection's `action` (`reason:
    \"reconnect_required\"`).

    `scope` is always `full` for these channels (`listings` is for Airbnb and PMS connections). Expedia:
    the import re-reads the account's properties and imports each property's reservations, conversations
    and reviews, recorded like every other import — `importId` is the run on `GET
    /v1/connections/{id}/imports`. An Expedia account whose latest import finished in full is imported
    again (`202`, a new `importId`) rather than answered `up_to_date`. The same resume is behind the
    `import_incomplete` action and its `fixUrl` on `GET /v1/connect`. See [Resume an
    import](https://repull.dev/docs/imports#resume-an-import).

    Args:
        id (str):
        body (StartConnectionImportBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StartConnectionImportResponse200 | StartConnectionImportResponse202]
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
    body: StartConnectionImportBody | Unset = UNSET,

) -> Error | StartConnectionImportResponse200 | StartConnectionImportResponse202 | None:
    r""" Start or resume an import of a connection

     Start an import of a connected account now. Airbnb and PMS connections (Hostaway, Guesty, Smoobu,
    Tokeet, Cloudbeds, Mews, Lodgify, OwnerRez, Hospitable and the other PMSs Repull connects) take two
    scopes:

    **`full`** — the import that runs when an account is first connected, again. Airbnb: listings with
    their calendars (pricing and availability), reservations, then payouts, reviews and conversations.
    PMS: listings, reservations and calendars. For an account that has never fully imported, e.g. a
    first import that never started or stalled. Returns `409 conflict` once the account has been fully
    imported (everything keeps syncing on its own after that).

    **`listings`** — picks up listings you've added on Airbnb or in your PMS since you connected. Re-
    reads the connected account's listings now: a new property comes in as a new listing, together with
    its calendar (pricing and availability), and existing listings are refreshed. On an Airbnb full-
    access connection Repull is the source of your calendars, so for listings already in Repull the
    nights Repull holds are kept as they are and only the nights it is missing are filled in from Airbnb
    (for example, the calendar of a listing that was connected while unlisted on Airbnb); on read-only
    and messaging connections calendars are re-read from Airbnb. On a PMS connection, when new
    properties come in, their reservations are imported too. Nothing else is re-imported. The same
    import runs on its own once a day for every connected Airbnb and PMS account (on a PMS, new
    properties only), and when an Airbnb host reconnects. A booking on a PMS property Repull has not
    imported yet also brings that property in at once.

    With no body, Repull chooses: `full` for an account that has never fully imported, `listings`
    otherwise.

    New listings obey your plan's active-listing limit: past it they arrive inactive (not billed) and
    you can activate them with `PATCH /v1/listings/{id}`; on Airbnb an unlisted property also arrives
    inactive. Activating a listing imports anything it is missing, including its calendar. Existing
    listings keep their status.

    Every scope runs in the background (`202`) and is recorded like any other import: follow it on `GET
    /v1/connections/{id}/imports` (`importId`, when returned, is its id there) or wait for
    `account.import.completed`. An import no worker picks up within 10 minutes ends `failed` with reason
    `did_not_start` (and `account.import.failed`); call this again. A new request also replaces such an
    import itself (`replacedImportId`).

    Airbnb and PMS: returns `409 conflict` while an import of the account is already running, and `409
    connection_reauth_required` when the account is disconnected.

    **Booking.com Extranet, Vrbo and Expedia: resume an import.** For a `booking_extranet`, `vrbo` or
    `expedia` connection this resumes the account's unfinished import, or starts one when none has run.
    The host does not sign in again and no new invite is needed. It is idempotent, so it is safe to call
    from a button or a retry loop:

    - `202`, `status: \"queued\"`: the last import stopped (it completed `partial`, `failed`, or made no
    progress for an hour) or none ran, and the import is running again. `importId` is the run (the same
    id as the stalled run when it was resumed in place), and `replacedImportId` is the earlier run it
    takes over from.
    - `200`, `status: \"running\"`: an import is running and progressing. Nothing new was started;
    `importId` is that run.
    - `200`, `status: \"up_to_date\"`: the latest import finished in full. There is nothing to resume.
    - `409 connection_reauth_required`: the login is signed out, so only the host can fix it. Send them
    to the connection's `fixUrl` on `GET /v1/connect`. When Booking.com refuses the Extranet user's
    sign-in, the error also carries that link as `fixUrl`, and the connection's `action` (`reason:
    \"reconnect_required\"`).

    `scope` is always `full` for these channels (`listings` is for Airbnb and PMS connections). Expedia:
    the import re-reads the account's properties and imports each property's reservations, conversations
    and reviews, recorded like every other import — `importId` is the run on `GET
    /v1/connections/{id}/imports`. An Expedia account whose latest import finished in full is imported
    again (`202`, a new `importId`) rather than answered `up_to_date`. The same resume is behind the
    `import_incomplete` action and its `fixUrl` on `GET /v1/connect`. See [Resume an
    import](https://repull.dev/docs/imports#resume-an-import).

    Args:
        id (str):
        body (StartConnectionImportBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StartConnectionImportResponse200 | StartConnectionImportResponse202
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
    body: StartConnectionImportBody | Unset = UNSET,

) -> Response[Error | StartConnectionImportResponse200 | StartConnectionImportResponse202]:
    r""" Start or resume an import of a connection

     Start an import of a connected account now. Airbnb and PMS connections (Hostaway, Guesty, Smoobu,
    Tokeet, Cloudbeds, Mews, Lodgify, OwnerRez, Hospitable and the other PMSs Repull connects) take two
    scopes:

    **`full`** — the import that runs when an account is first connected, again. Airbnb: listings with
    their calendars (pricing and availability), reservations, then payouts, reviews and conversations.
    PMS: listings, reservations and calendars. For an account that has never fully imported, e.g. a
    first import that never started or stalled. Returns `409 conflict` once the account has been fully
    imported (everything keeps syncing on its own after that).

    **`listings`** — picks up listings you've added on Airbnb or in your PMS since you connected. Re-
    reads the connected account's listings now: a new property comes in as a new listing, together with
    its calendar (pricing and availability), and existing listings are refreshed. On an Airbnb full-
    access connection Repull is the source of your calendars, so for listings already in Repull the
    nights Repull holds are kept as they are and only the nights it is missing are filled in from Airbnb
    (for example, the calendar of a listing that was connected while unlisted on Airbnb); on read-only
    and messaging connections calendars are re-read from Airbnb. On a PMS connection, when new
    properties come in, their reservations are imported too. Nothing else is re-imported. The same
    import runs on its own once a day for every connected Airbnb and PMS account (on a PMS, new
    properties only), and when an Airbnb host reconnects. A booking on a PMS property Repull has not
    imported yet also brings that property in at once.

    With no body, Repull chooses: `full` for an account that has never fully imported, `listings`
    otherwise.

    New listings obey your plan's active-listing limit: past it they arrive inactive (not billed) and
    you can activate them with `PATCH /v1/listings/{id}`; on Airbnb an unlisted property also arrives
    inactive. Activating a listing imports anything it is missing, including its calendar. Existing
    listings keep their status.

    Every scope runs in the background (`202`) and is recorded like any other import: follow it on `GET
    /v1/connections/{id}/imports` (`importId`, when returned, is its id there) or wait for
    `account.import.completed`. An import no worker picks up within 10 minutes ends `failed` with reason
    `did_not_start` (and `account.import.failed`); call this again. A new request also replaces such an
    import itself (`replacedImportId`).

    Airbnb and PMS: returns `409 conflict` while an import of the account is already running, and `409
    connection_reauth_required` when the account is disconnected.

    **Booking.com Extranet, Vrbo and Expedia: resume an import.** For a `booking_extranet`, `vrbo` or
    `expedia` connection this resumes the account's unfinished import, or starts one when none has run.
    The host does not sign in again and no new invite is needed. It is idempotent, so it is safe to call
    from a button or a retry loop:

    - `202`, `status: \"queued\"`: the last import stopped (it completed `partial`, `failed`, or made no
    progress for an hour) or none ran, and the import is running again. `importId` is the run (the same
    id as the stalled run when it was resumed in place), and `replacedImportId` is the earlier run it
    takes over from.
    - `200`, `status: \"running\"`: an import is running and progressing. Nothing new was started;
    `importId` is that run.
    - `200`, `status: \"up_to_date\"`: the latest import finished in full. There is nothing to resume.
    - `409 connection_reauth_required`: the login is signed out, so only the host can fix it. Send them
    to the connection's `fixUrl` on `GET /v1/connect`. When Booking.com refuses the Extranet user's
    sign-in, the error also carries that link as `fixUrl`, and the connection's `action` (`reason:
    \"reconnect_required\"`).

    `scope` is always `full` for these channels (`listings` is for Airbnb and PMS connections). Expedia:
    the import re-reads the account's properties and imports each property's reservations, conversations
    and reviews, recorded like every other import — `importId` is the run on `GET
    /v1/connections/{id}/imports`. An Expedia account whose latest import finished in full is imported
    again (`202`, a new `importId`) rather than answered `up_to_date`. The same resume is behind the
    `import_incomplete` action and its `fixUrl` on `GET /v1/connect`. See [Resume an
    import](https://repull.dev/docs/imports#resume-an-import).

    Args:
        id (str):
        body (StartConnectionImportBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StartConnectionImportResponse200 | StartConnectionImportResponse202]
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
    body: StartConnectionImportBody | Unset = UNSET,

) -> Error | StartConnectionImportResponse200 | StartConnectionImportResponse202 | None:
    r""" Start or resume an import of a connection

     Start an import of a connected account now. Airbnb and PMS connections (Hostaway, Guesty, Smoobu,
    Tokeet, Cloudbeds, Mews, Lodgify, OwnerRez, Hospitable and the other PMSs Repull connects) take two
    scopes:

    **`full`** — the import that runs when an account is first connected, again. Airbnb: listings with
    their calendars (pricing and availability), reservations, then payouts, reviews and conversations.
    PMS: listings, reservations and calendars. For an account that has never fully imported, e.g. a
    first import that never started or stalled. Returns `409 conflict` once the account has been fully
    imported (everything keeps syncing on its own after that).

    **`listings`** — picks up listings you've added on Airbnb or in your PMS since you connected. Re-
    reads the connected account's listings now: a new property comes in as a new listing, together with
    its calendar (pricing and availability), and existing listings are refreshed. On an Airbnb full-
    access connection Repull is the source of your calendars, so for listings already in Repull the
    nights Repull holds are kept as they are and only the nights it is missing are filled in from Airbnb
    (for example, the calendar of a listing that was connected while unlisted on Airbnb); on read-only
    and messaging connections calendars are re-read from Airbnb. On a PMS connection, when new
    properties come in, their reservations are imported too. Nothing else is re-imported. The same
    import runs on its own once a day for every connected Airbnb and PMS account (on a PMS, new
    properties only), and when an Airbnb host reconnects. A booking on a PMS property Repull has not
    imported yet also brings that property in at once.

    With no body, Repull chooses: `full` for an account that has never fully imported, `listings`
    otherwise.

    New listings obey your plan's active-listing limit: past it they arrive inactive (not billed) and
    you can activate them with `PATCH /v1/listings/{id}`; on Airbnb an unlisted property also arrives
    inactive. Activating a listing imports anything it is missing, including its calendar. Existing
    listings keep their status.

    Every scope runs in the background (`202`) and is recorded like any other import: follow it on `GET
    /v1/connections/{id}/imports` (`importId`, when returned, is its id there) or wait for
    `account.import.completed`. An import no worker picks up within 10 minutes ends `failed` with reason
    `did_not_start` (and `account.import.failed`); call this again. A new request also replaces such an
    import itself (`replacedImportId`).

    Airbnb and PMS: returns `409 conflict` while an import of the account is already running, and `409
    connection_reauth_required` when the account is disconnected.

    **Booking.com Extranet, Vrbo and Expedia: resume an import.** For a `booking_extranet`, `vrbo` or
    `expedia` connection this resumes the account's unfinished import, or starts one when none has run.
    The host does not sign in again and no new invite is needed. It is idempotent, so it is safe to call
    from a button or a retry loop:

    - `202`, `status: \"queued\"`: the last import stopped (it completed `partial`, `failed`, or made no
    progress for an hour) or none ran, and the import is running again. `importId` is the run (the same
    id as the stalled run when it was resumed in place), and `replacedImportId` is the earlier run it
    takes over from.
    - `200`, `status: \"running\"`: an import is running and progressing. Nothing new was started;
    `importId` is that run.
    - `200`, `status: \"up_to_date\"`: the latest import finished in full. There is nothing to resume.
    - `409 connection_reauth_required`: the login is signed out, so only the host can fix it. Send them
    to the connection's `fixUrl` on `GET /v1/connect`. When Booking.com refuses the Extranet user's
    sign-in, the error also carries that link as `fixUrl`, and the connection's `action` (`reason:
    \"reconnect_required\"`).

    `scope` is always `full` for these channels (`listings` is for Airbnb and PMS connections). Expedia:
    the import re-reads the account's properties and imports each property's reservations, conversations
    and reviews, recorded like every other import — `importId` is the run on `GET
    /v1/connections/{id}/imports`. An Expedia account whose latest import finished in full is imported
    again (`202`, a new `importId`) rather than answered `up_to_date`. The same resume is behind the
    `import_incomplete` action and its `fixUrl` on `GET /v1/connect`. See [Resume an
    import](https://repull.dev/docs/imports#resume-an-import).

    Args:
        id (str):
        body (StartConnectionImportBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StartConnectionImportResponse200 | StartConnectionImportResponse202
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
