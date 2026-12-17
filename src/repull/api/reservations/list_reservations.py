from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_reservations_include import ListReservationsInclude
from ...models.list_reservations_status import ListReservationsStatus
from ...models.reservation_list_response import ReservationListResponse
from ...types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime



def _get_kwargs(
    *,
    account: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    platform: str | Unset = UNSET,
    status: ListReservationsStatus | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    check_in_after: datetime.date | Unset = UNSET,
    check_in_before: datetime.date | Unset = UNSET,
    check_out_after: datetime.date | Unset = UNSET,
    check_out_before: datetime.date | Unset = UNSET,
    check_in_from: datetime.date | Unset = UNSET,
    check_in_to: datetime.date | Unset = UNSET,
    checkInAfter: datetime.date | Unset = UNSET,
    checkInBefore: datetime.date | Unset = UNSET,
    checkOutAfter: datetime.date | Unset = UNSET,
    checkOutBefore: datetime.date | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    confirmationCode: str | Unset = UNSET,
    airbnb_listing_id: str | Unset = UNSET,
    include: ListReservationsInclude | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    updated_since: datetime.datetime | Unset = UNSET,
    include_total: bool | Unset = True,
    x_schema: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_schema, Unset):
        headers["X-Schema"] = x_schema



    

    params: dict[str, Any] = {}

    params["account"] = account

    params["limit"] = limit

    params["cursor"] = cursor

    params["offset"] = offset

    params["platform"] = platform

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["listingId"] = listing_id

    json_check_in_after: str | Unset = UNSET
    if not isinstance(check_in_after, Unset):
        json_check_in_after = check_in_after.isoformat()
    params["check_in_after"] = json_check_in_after

    json_check_in_before: str | Unset = UNSET
    if not isinstance(check_in_before, Unset):
        json_check_in_before = check_in_before.isoformat()
    params["check_in_before"] = json_check_in_before

    json_check_out_after: str | Unset = UNSET
    if not isinstance(check_out_after, Unset):
        json_check_out_after = check_out_after.isoformat()
    params["check_out_after"] = json_check_out_after

    json_check_out_before: str | Unset = UNSET
    if not isinstance(check_out_before, Unset):
        json_check_out_before = check_out_before.isoformat()
    params["check_out_before"] = json_check_out_before

    json_check_in_from: str | Unset = UNSET
    if not isinstance(check_in_from, Unset):
        json_check_in_from = check_in_from.isoformat()
    params["checkInFrom"] = json_check_in_from

    json_check_in_to: str | Unset = UNSET
    if not isinstance(check_in_to, Unset):
        json_check_in_to = check_in_to.isoformat()
    params["checkInTo"] = json_check_in_to

    json_checkInAfter: str | Unset = UNSET
    if not isinstance(checkInAfter, Unset):
        json_checkInAfter = checkInAfter.isoformat()
    params["checkInAfter"] = json_checkInAfter

    json_checkInBefore: str | Unset = UNSET
    if not isinstance(checkInBefore, Unset):
        json_checkInBefore = checkInBefore.isoformat()
    params["checkInBefore"] = json_checkInBefore

    json_checkOutAfter: str | Unset = UNSET
    if not isinstance(checkOutAfter, Unset):
        json_checkOutAfter = checkOutAfter.isoformat()
    params["checkOutAfter"] = json_checkOutAfter

    json_checkOutBefore: str | Unset = UNSET
    if not isinstance(checkOutBefore, Unset):
        json_checkOutBefore = checkOutBefore.isoformat()
    params["checkOutBefore"] = json_checkOutBefore

    params["confirmation_code"] = confirmation_code

    params["confirmationCode"] = confirmationCode

    params["airbnb_listing_id"] = airbnb_listing_id

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include.value

    params["include"] = json_include

    json_start_date: str | Unset = UNSET
    if not isinstance(start_date, Unset):
        json_start_date = start_date.isoformat()
    params["start_date"] = json_start_date

    json_end_date: str | Unset = UNSET
    if not isinstance(end_date, Unset):
        json_end_date = end_date.isoformat()
    params["end_date"] = json_end_date

    json_updated_since: str | Unset = UNSET
    if not isinstance(updated_since, Unset):
        json_updated_since = updated_since.isoformat()
    params["updated_since"] = json_updated_since

    params["include_total"] = include_total


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/reservations",
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ReservationListResponse | None:
    if response.status_code == 200:
        response_200 = ReservationListResponse.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ReservationListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    account: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    platform: str | Unset = UNSET,
    status: ListReservationsStatus | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    check_in_after: datetime.date | Unset = UNSET,
    check_in_before: datetime.date | Unset = UNSET,
    check_out_after: datetime.date | Unset = UNSET,
    check_out_before: datetime.date | Unset = UNSET,
    check_in_from: datetime.date | Unset = UNSET,
    check_in_to: datetime.date | Unset = UNSET,
    checkInAfter: datetime.date | Unset = UNSET,
    checkInBefore: datetime.date | Unset = UNSET,
    checkOutAfter: datetime.date | Unset = UNSET,
    checkOutBefore: datetime.date | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    confirmationCode: str | Unset = UNSET,
    airbnb_listing_id: str | Unset = UNSET,
    include: ListReservationsInclude | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    updated_since: datetime.datetime | Unset = UNSET,
    include_total: bool | Unset = True,
    x_schema: str | Unset = UNSET,

) -> Response[Error | ReservationListResponse]:
    """ List reservations

     Cursor-paginated list of reservations across all connected PMS platforms. Filter by platform,
    status, listing, or check-in date range.

    **Pagination:** Walk pages with `?cursor=` — pass `pagination.nextCursor` from one response back as
    `?cursor=` on the next request. Stop when `pagination.hasMore` is `false`. `limit` defaults to 50,
    max 100; requesting more returns 422 (no silent truncation).

    `?offset=` is also accepted as a first-class alias for shallow paging (0..10000) — see the `offset`
    parameter below. Mutually exclusive with `cursor`. For deep pagination cursor remains O(1) per page;
    offset > 10000 returns 422 with a docs link.

    **Incremental sync (only changes since last poll):** pass `?updated_since=<ISO8601>` to receive only
    reservations amended, cancelled, or created at or after that instant — no full re-walk. Each row
    carries `updatedAt`; the last row of the final page is your next watermark. Note that
    `updated_since` changes the page ordering to `updatedAt ASC, id ASC` (and the cursor with it) so
    mid-walk amendments cannot be skipped — see the parameter description for the full contract.

    Reservations on inactive listings are left out (counts and cursors included); they keep syncing and
    reappear once the listing is activated. Filtering by an inactive listing (`listing_id`) returns `403
    listing_inactive`.

    Args:
        account (str | Unset):  Example: airbnb:79730216.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        platform (str | Unset):
        status (ListReservationsStatus | Unset):
        listing_id (int | Unset):
        check_in_after (datetime.date | Unset):  Example: 2026-05-31.
        check_in_before (datetime.date | Unset):  Example: 2026-05-31.
        check_out_after (datetime.date | Unset):  Example: 2026-05-31.
        check_out_before (datetime.date | Unset):  Example: 2026-05-31.
        check_in_from (datetime.date | Unset):
        check_in_to (datetime.date | Unset):
        checkInAfter (datetime.date | Unset):
        checkInBefore (datetime.date | Unset):
        checkOutAfter (datetime.date | Unset):
        checkOutBefore (datetime.date | Unset):
        confirmation_code (str | Unset):  Example: HMABCD1234.
        confirmationCode (str | Unset):
        airbnb_listing_id (str | Unset):  Example: 1661943679899992789.
        include (ListReservationsInclude | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        updated_since (datetime.datetime | Unset):  Example: 2026-08-01T00:00:00Z.
        include_total (bool | Unset):  Default: True.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReservationListResponse]
     """


    kwargs = _get_kwargs(
        account=account,
limit=limit,
cursor=cursor,
offset=offset,
platform=platform,
status=status,
listing_id=listing_id,
check_in_after=check_in_after,
check_in_before=check_in_before,
check_out_after=check_out_after,
check_out_before=check_out_before,
check_in_from=check_in_from,
check_in_to=check_in_to,
checkInAfter=checkInAfter,
checkInBefore=checkInBefore,
checkOutAfter=checkOutAfter,
checkOutBefore=checkOutBefore,
confirmation_code=confirmation_code,
confirmationCode=confirmationCode,
airbnb_listing_id=airbnb_listing_id,
include=include,
start_date=start_date,
end_date=end_date,
updated_since=updated_since,
include_total=include_total,
x_schema=x_schema,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    account: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    platform: str | Unset = UNSET,
    status: ListReservationsStatus | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    check_in_after: datetime.date | Unset = UNSET,
    check_in_before: datetime.date | Unset = UNSET,
    check_out_after: datetime.date | Unset = UNSET,
    check_out_before: datetime.date | Unset = UNSET,
    check_in_from: datetime.date | Unset = UNSET,
    check_in_to: datetime.date | Unset = UNSET,
    checkInAfter: datetime.date | Unset = UNSET,
    checkInBefore: datetime.date | Unset = UNSET,
    checkOutAfter: datetime.date | Unset = UNSET,
    checkOutBefore: datetime.date | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    confirmationCode: str | Unset = UNSET,
    airbnb_listing_id: str | Unset = UNSET,
    include: ListReservationsInclude | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    updated_since: datetime.datetime | Unset = UNSET,
    include_total: bool | Unset = True,
    x_schema: str | Unset = UNSET,

) -> Error | ReservationListResponse | None:
    """ List reservations

     Cursor-paginated list of reservations across all connected PMS platforms. Filter by platform,
    status, listing, or check-in date range.

    **Pagination:** Walk pages with `?cursor=` — pass `pagination.nextCursor` from one response back as
    `?cursor=` on the next request. Stop when `pagination.hasMore` is `false`. `limit` defaults to 50,
    max 100; requesting more returns 422 (no silent truncation).

    `?offset=` is also accepted as a first-class alias for shallow paging (0..10000) — see the `offset`
    parameter below. Mutually exclusive with `cursor`. For deep pagination cursor remains O(1) per page;
    offset > 10000 returns 422 with a docs link.

    **Incremental sync (only changes since last poll):** pass `?updated_since=<ISO8601>` to receive only
    reservations amended, cancelled, or created at or after that instant — no full re-walk. Each row
    carries `updatedAt`; the last row of the final page is your next watermark. Note that
    `updated_since` changes the page ordering to `updatedAt ASC, id ASC` (and the cursor with it) so
    mid-walk amendments cannot be skipped — see the parameter description for the full contract.

    Reservations on inactive listings are left out (counts and cursors included); they keep syncing and
    reappear once the listing is activated. Filtering by an inactive listing (`listing_id`) returns `403
    listing_inactive`.

    Args:
        account (str | Unset):  Example: airbnb:79730216.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        platform (str | Unset):
        status (ListReservationsStatus | Unset):
        listing_id (int | Unset):
        check_in_after (datetime.date | Unset):  Example: 2026-05-31.
        check_in_before (datetime.date | Unset):  Example: 2026-05-31.
        check_out_after (datetime.date | Unset):  Example: 2026-05-31.
        check_out_before (datetime.date | Unset):  Example: 2026-05-31.
        check_in_from (datetime.date | Unset):
        check_in_to (datetime.date | Unset):
        checkInAfter (datetime.date | Unset):
        checkInBefore (datetime.date | Unset):
        checkOutAfter (datetime.date | Unset):
        checkOutBefore (datetime.date | Unset):
        confirmation_code (str | Unset):  Example: HMABCD1234.
        confirmationCode (str | Unset):
        airbnb_listing_id (str | Unset):  Example: 1661943679899992789.
        include (ListReservationsInclude | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        updated_since (datetime.datetime | Unset):  Example: 2026-08-01T00:00:00Z.
        include_total (bool | Unset):  Default: True.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReservationListResponse
     """


    return sync_detailed(
        client=client,
account=account,
limit=limit,
cursor=cursor,
offset=offset,
platform=platform,
status=status,
listing_id=listing_id,
check_in_after=check_in_after,
check_in_before=check_in_before,
check_out_after=check_out_after,
check_out_before=check_out_before,
check_in_from=check_in_from,
check_in_to=check_in_to,
checkInAfter=checkInAfter,
checkInBefore=checkInBefore,
checkOutAfter=checkOutAfter,
checkOutBefore=checkOutBefore,
confirmation_code=confirmation_code,
confirmationCode=confirmationCode,
airbnb_listing_id=airbnb_listing_id,
include=include,
start_date=start_date,
end_date=end_date,
updated_since=updated_since,
include_total=include_total,
x_schema=x_schema,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    account: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    platform: str | Unset = UNSET,
    status: ListReservationsStatus | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    check_in_after: datetime.date | Unset = UNSET,
    check_in_before: datetime.date | Unset = UNSET,
    check_out_after: datetime.date | Unset = UNSET,
    check_out_before: datetime.date | Unset = UNSET,
    check_in_from: datetime.date | Unset = UNSET,
    check_in_to: datetime.date | Unset = UNSET,
    checkInAfter: datetime.date | Unset = UNSET,
    checkInBefore: datetime.date | Unset = UNSET,
    checkOutAfter: datetime.date | Unset = UNSET,
    checkOutBefore: datetime.date | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    confirmationCode: str | Unset = UNSET,
    airbnb_listing_id: str | Unset = UNSET,
    include: ListReservationsInclude | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    updated_since: datetime.datetime | Unset = UNSET,
    include_total: bool | Unset = True,
    x_schema: str | Unset = UNSET,

) -> Response[Error | ReservationListResponse]:
    """ List reservations

     Cursor-paginated list of reservations across all connected PMS platforms. Filter by platform,
    status, listing, or check-in date range.

    **Pagination:** Walk pages with `?cursor=` — pass `pagination.nextCursor` from one response back as
    `?cursor=` on the next request. Stop when `pagination.hasMore` is `false`. `limit` defaults to 50,
    max 100; requesting more returns 422 (no silent truncation).

    `?offset=` is also accepted as a first-class alias for shallow paging (0..10000) — see the `offset`
    parameter below. Mutually exclusive with `cursor`. For deep pagination cursor remains O(1) per page;
    offset > 10000 returns 422 with a docs link.

    **Incremental sync (only changes since last poll):** pass `?updated_since=<ISO8601>` to receive only
    reservations amended, cancelled, or created at or after that instant — no full re-walk. Each row
    carries `updatedAt`; the last row of the final page is your next watermark. Note that
    `updated_since` changes the page ordering to `updatedAt ASC, id ASC` (and the cursor with it) so
    mid-walk amendments cannot be skipped — see the parameter description for the full contract.

    Reservations on inactive listings are left out (counts and cursors included); they keep syncing and
    reappear once the listing is activated. Filtering by an inactive listing (`listing_id`) returns `403
    listing_inactive`.

    Args:
        account (str | Unset):  Example: airbnb:79730216.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        platform (str | Unset):
        status (ListReservationsStatus | Unset):
        listing_id (int | Unset):
        check_in_after (datetime.date | Unset):  Example: 2026-05-31.
        check_in_before (datetime.date | Unset):  Example: 2026-05-31.
        check_out_after (datetime.date | Unset):  Example: 2026-05-31.
        check_out_before (datetime.date | Unset):  Example: 2026-05-31.
        check_in_from (datetime.date | Unset):
        check_in_to (datetime.date | Unset):
        checkInAfter (datetime.date | Unset):
        checkInBefore (datetime.date | Unset):
        checkOutAfter (datetime.date | Unset):
        checkOutBefore (datetime.date | Unset):
        confirmation_code (str | Unset):  Example: HMABCD1234.
        confirmationCode (str | Unset):
        airbnb_listing_id (str | Unset):  Example: 1661943679899992789.
        include (ListReservationsInclude | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        updated_since (datetime.datetime | Unset):  Example: 2026-08-01T00:00:00Z.
        include_total (bool | Unset):  Default: True.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReservationListResponse]
     """


    kwargs = _get_kwargs(
        account=account,
limit=limit,
cursor=cursor,
offset=offset,
platform=platform,
status=status,
listing_id=listing_id,
check_in_after=check_in_after,
check_in_before=check_in_before,
check_out_after=check_out_after,
check_out_before=check_out_before,
check_in_from=check_in_from,
check_in_to=check_in_to,
checkInAfter=checkInAfter,
checkInBefore=checkInBefore,
checkOutAfter=checkOutAfter,
checkOutBefore=checkOutBefore,
confirmation_code=confirmation_code,
confirmationCode=confirmationCode,
airbnb_listing_id=airbnb_listing_id,
include=include,
start_date=start_date,
end_date=end_date,
updated_since=updated_since,
include_total=include_total,
x_schema=x_schema,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    account: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    platform: str | Unset = UNSET,
    status: ListReservationsStatus | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    check_in_after: datetime.date | Unset = UNSET,
    check_in_before: datetime.date | Unset = UNSET,
    check_out_after: datetime.date | Unset = UNSET,
    check_out_before: datetime.date | Unset = UNSET,
    check_in_from: datetime.date | Unset = UNSET,
    check_in_to: datetime.date | Unset = UNSET,
    checkInAfter: datetime.date | Unset = UNSET,
    checkInBefore: datetime.date | Unset = UNSET,
    checkOutAfter: datetime.date | Unset = UNSET,
    checkOutBefore: datetime.date | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    confirmationCode: str | Unset = UNSET,
    airbnb_listing_id: str | Unset = UNSET,
    include: ListReservationsInclude | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    updated_since: datetime.datetime | Unset = UNSET,
    include_total: bool | Unset = True,
    x_schema: str | Unset = UNSET,

) -> Error | ReservationListResponse | None:
    """ List reservations

     Cursor-paginated list of reservations across all connected PMS platforms. Filter by platform,
    status, listing, or check-in date range.

    **Pagination:** Walk pages with `?cursor=` — pass `pagination.nextCursor` from one response back as
    `?cursor=` on the next request. Stop when `pagination.hasMore` is `false`. `limit` defaults to 50,
    max 100; requesting more returns 422 (no silent truncation).

    `?offset=` is also accepted as a first-class alias for shallow paging (0..10000) — see the `offset`
    parameter below. Mutually exclusive with `cursor`. For deep pagination cursor remains O(1) per page;
    offset > 10000 returns 422 with a docs link.

    **Incremental sync (only changes since last poll):** pass `?updated_since=<ISO8601>` to receive only
    reservations amended, cancelled, or created at or after that instant — no full re-walk. Each row
    carries `updatedAt`; the last row of the final page is your next watermark. Note that
    `updated_since` changes the page ordering to `updatedAt ASC, id ASC` (and the cursor with it) so
    mid-walk amendments cannot be skipped — see the parameter description for the full contract.

    Reservations on inactive listings are left out (counts and cursors included); they keep syncing and
    reappear once the listing is activated. Filtering by an inactive listing (`listing_id`) returns `403
    listing_inactive`.

    Args:
        account (str | Unset):  Example: airbnb:79730216.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        platform (str | Unset):
        status (ListReservationsStatus | Unset):
        listing_id (int | Unset):
        check_in_after (datetime.date | Unset):  Example: 2026-05-31.
        check_in_before (datetime.date | Unset):  Example: 2026-05-31.
        check_out_after (datetime.date | Unset):  Example: 2026-05-31.
        check_out_before (datetime.date | Unset):  Example: 2026-05-31.
        check_in_from (datetime.date | Unset):
        check_in_to (datetime.date | Unset):
        checkInAfter (datetime.date | Unset):
        checkInBefore (datetime.date | Unset):
        checkOutAfter (datetime.date | Unset):
        checkOutBefore (datetime.date | Unset):
        confirmation_code (str | Unset):  Example: HMABCD1234.
        confirmationCode (str | Unset):
        airbnb_listing_id (str | Unset):  Example: 1661943679899992789.
        include (ListReservationsInclude | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        updated_since (datetime.datetime | Unset):  Example: 2026-08-01T00:00:00Z.
        include_total (bool | Unset):  Default: True.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReservationListResponse
     """


    return (await asyncio_detailed(
        client=client,
account=account,
limit=limit,
cursor=cursor,
offset=offset,
platform=platform,
status=status,
listing_id=listing_id,
check_in_after=check_in_after,
check_in_before=check_in_before,
check_out_after=check_out_after,
check_out_before=check_out_before,
check_in_from=check_in_from,
check_in_to=check_in_to,
checkInAfter=checkInAfter,
checkInBefore=checkInBefore,
checkOutAfter=checkOutAfter,
checkOutBefore=checkOutBefore,
confirmation_code=confirmation_code,
confirmationCode=confirmationCode,
airbnb_listing_id=airbnb_listing_id,
include=include,
start_date=start_date,
end_date=end_date,
updated_since=updated_since,
include_total=include_total,
x_schema=x_schema,

    )).parsed
