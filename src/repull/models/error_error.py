from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.error_error_credits import ErrorErrorCredits
  from ..models.error_error_listings_item import ErrorErrorListingsItem
  from ..models.error_error_support import ErrorErrorSupport
  from ..models.error_error_upgrade import ErrorErrorUpgrade
  from ..models.error_error_upstream import ErrorErrorUpstream





T = TypeVar("T", bound="ErrorError")



@_attrs_define
class ErrorError:
    """ 
        Attributes:
            code (str): Stable machine-parseable error identifier. Match on this for retry logic. Codes are namespaced and
                never change meaning. Example: invalid_params.
            message (str): Human-readable cause. Echoes the offending value when relevant. Example: The check_in_after
                parameter must be an ISO 8601 date (YYYY-MM-DD or YYYY-MM-DDTHH:mm:ssZ). You sent: 'garbage'..
            fix (str): Exact recovery steps. Surface this verbatim in your UI / agent reasoning trace — it is written to be
                actionable without further reading. Example: Pass check_in_after as a string in ISO 8601 format. Example:
                ?check_in_after=2026-01-15.
            docs_url (str): Canonical write-up for this error code. URL pattern: `https://repull.dev/docs/errors/{code}`.
                Example: https://repull.dev/docs/errors/invalid_params.
            request_id (str): Opaque per-request id. Mirrors the `x-request-id` response header. Capture it before retrying
                so logs can be correlated. Example: req_01J5X7Y8Z9ABCDEF12345678.
            field (str | Unset): Body field, query param, or path segment the error is about. Present when the error is
                parameter-specific. Example: check_in_after.
            value_received (Any | Unset): Echo of the offending value (truncated to 200 chars). Useful for debugging — helps
                callers see what the server actually parsed. Example: garbage.
            valid_values (list[str] | Unset): Allowed values when the error is enum-related (e.g. unknown `provider`,
                unknown `status`). Example: ['airbnb', 'booking', 'vrbo'].
            valid_params (list[str] | Unset): Sorted list of every query param this endpoint accepts. Present on `code:
                "unknown_params"` (HTTP 422) so SDK consumers can self-correct without reading docs. Example: ['cursor',
                'has_reservation', 'include_total', 'limit', 'listingId', 'q'].
            endpoint (str | Unset): The endpoint path that produced the error. Present on `code: "unknown_params"` so
                consumers can match validation failures to the operation they invoked. Example: /v1/guests.
            did_you_mean (str | Unset): Suggestion for typos and near-matches. Present when the server can guess the intent.
                Example: check_in_after.
            previous_code (str | Unset): The `code` THIS response used to carry, for callers whose branch still matches the
                old string. A migration aid with a deprecation window — **`code` is canonical, always match on that.**

                Present only where an endpoint's classification actually changed, never as a permanent synonym, and it
                disappears from a response as soon as the canonical code and the old one agree.

                The live case: the reviews, messaging, check-in-guide, alteration-answer and Airbnb-pull endpoints used to
                report EVERY Airbnb failure as `500 airbnb_error`, including refusals Airbnb will repeat forever. They now
                classify the same way every other Airbnb write does — an Airbnb 4xx is `422 airbnb_rejected` (fix the request),
                5xx and timeouts stay `502 airbnb_error` (retry with backoff), and a dead grant is `403
                connection_reauth_required`. Those responses carry `previous_code: "airbnb_error"`. **Removed in v2** — migrate
                your branches to `code` before then. Example: airbnb_error.
            listing_ids (list[str] | Unset): Every inactive listing the request involved. Present on `code:
                "listing_inactive"` (HTTP 403) — activate these ids and retry. Example: ['12345'].
            listings (list[ErrorErrorListingsItem] | Unset): The same inactive listings with their names, so you can show
                the user which ones to activate. Present on `code: "listing_inactive"` (HTTP 403). `name` is null only when the
                request did not resolve it.
            listing_id (str | Unset): The single Repull listing the error is about. Present on `code:
                "listing_not_api_connected"` (HTTP 403). Example: 98707.
            airbnb_listing_id (str | Unset): Airbnb's own id for that listing, so the host can find it in Airbnb. Present on
                `code: "listing_not_api_connected"` (HTTP 403). Example: 11223344.
            sync_category (str | Unset): The listing's current Airbnb API sync category — why the write was refused. Present
                on `code: "listing_not_api_connected"` (HTTP 403). Example: none.
            retry_after (int | Unset): Seconds the client should wait before retrying. Mirrors the `Retry-After` HTTP
                header. Present on rate-limit responses and on transient upstream failures that are safe to retry. Example: 60.
            upstream (ErrorErrorUpstream | Unset): The channel's own answer, kept in full. Present when Booking.com refused
                or failed the call (`booking_rejected`, `booking_error`, `booking_create_partial`, `booking_rate_limited`,
                `connection_reauth_required`). `body` is Booking.com's `errors` / `warnings` (with their codes) and `ruid`, or
                the XML / text it sent, capped at 4 KB. It is stored with the request, so quoting `request_id` to support is
                enough — no need to resend the call. Example: {'provider': 'booking', 'status': 400, 'body': {'errors':
                [{'code': 1006, 'message': 'Invalid legal entity id'}], 'warnings': [], 'ruid': 'UmFuZG9tSVYkc2RlIyh9YW1'}}.
            tier (str | Unset): The plan the request was counted against. Present on quota refusals (`rate_limit_exceeded`,
                `daily_limit_exceeded`, `credits_exhausted`) and on `billing_required`. Example: free.
            scope (str | Unset): Which limit refused the request: `monthly` (the plan's request quota), `daily` (the daily
                loop guard), the daily AI quota, or `per_api_key` (the per-minute limiter: wait `Retry-After`, nothing else).
                Example: monthly.
            limit (int | Unset): The limit that was reached. Present on quota refusals. Example: 1000.
            used (int | Unset): How much of `limit` is used. Present on quota refusals. Example: 1000.
            resets_at (datetime.datetime | Unset): When the refused quota resets. Present on quota refusals. Example:
                2026-12-01T00:00:00.000Z.
            spend_cap_usd (float | Unset): Your monthly spend cap in USD. Present on `spend_cap_reached`. Example: 50.
            spent_usd (float | Unset): Spent this month on requests beyond your plan's quota, in USD. Present on
                `spend_cap_reached`. Example: 50.
            billing_url (str | Unset): Where to pay for the plan: the payment link set for your account, or the dashboard
                billing page. Present on `billing_required` (HTTP 402). Example: https://repull.dev/dashboard/billing.
            projected_monthly_requests (int | Unset): This month's requests extrapolated to the whole month — the usage
                `upgrade` was sized for. Present with `upgrade`. Example: 2858.
            upgrade (ErrorErrorUpgrade | Unset): The cheapest plan that covers your usage. Present on the monthly quota
                refusal (`rate_limit_exceeded`, `scope: "monthly"`), `credits_exhausted` and `daily_limit_exceeded`.
                `monthly_price_usd` is exactly what `checkout_url` charges for `listings`. `plan: "custom"` means no self-serve
                plan covers the usage (already on Starter, more than Starter's quotas, or more than 100 listings): email
                `contact_email`.
            credits_ (ErrorErrorCredits | Unset): Pay-as-you-go credits, the alternative to a plan change: past your plan's
                monthly quota, requests are served while the wallet has a balance. Present with `upgrade`.
            support (ErrorErrorSupport | Unset): LAST-RESORT contact handle. Only set on errors that genuinely cannot be
                self-fixed (billing dispute, account-state corruption, OAuth partner intervention). Never fall back to support
                before trying `fix` and `docs_url`.
     """

    code: str
    message: str
    fix: str
    docs_url: str
    request_id: str
    field: str | Unset = UNSET
    value_received: Any | Unset = UNSET
    valid_values: list[str] | Unset = UNSET
    valid_params: list[str] | Unset = UNSET
    endpoint: str | Unset = UNSET
    did_you_mean: str | Unset = UNSET
    previous_code: str | Unset = UNSET
    listing_ids: list[str] | Unset = UNSET
    listings: list[ErrorErrorListingsItem] | Unset = UNSET
    listing_id: str | Unset = UNSET
    airbnb_listing_id: str | Unset = UNSET
    sync_category: str | Unset = UNSET
    retry_after: int | Unset = UNSET
    upstream: ErrorErrorUpstream | Unset = UNSET
    tier: str | Unset = UNSET
    scope: str | Unset = UNSET
    limit: int | Unset = UNSET
    used: int | Unset = UNSET
    resets_at: datetime.datetime | Unset = UNSET
    spend_cap_usd: float | Unset = UNSET
    spent_usd: float | Unset = UNSET
    billing_url: str | Unset = UNSET
    projected_monthly_requests: int | Unset = UNSET
    upgrade: ErrorErrorUpgrade | Unset = UNSET
    credits_: ErrorErrorCredits | Unset = UNSET
    support: ErrorErrorSupport | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_error_credits import ErrorErrorCredits
        from ..models.error_error_listings_item import ErrorErrorListingsItem
        from ..models.error_error_support import ErrorErrorSupport
        from ..models.error_error_upgrade import ErrorErrorUpgrade
        from ..models.error_error_upstream import ErrorErrorUpstream
        code = self.code

        message = self.message

        fix = self.fix

        docs_url = self.docs_url

        request_id = self.request_id

        field = self.field

        value_received = self.value_received

        valid_values: list[str] | Unset = UNSET
        if not isinstance(self.valid_values, Unset):
            valid_values = self.valid_values



        valid_params: list[str] | Unset = UNSET
        if not isinstance(self.valid_params, Unset):
            valid_params = self.valid_params



        endpoint = self.endpoint

        did_you_mean = self.did_you_mean

        previous_code = self.previous_code

        listing_ids: list[str] | Unset = UNSET
        if not isinstance(self.listing_ids, Unset):
            listing_ids = self.listing_ids



        listings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.listings, Unset):
            listings = []
            for listings_item_data in self.listings:
                listings_item = listings_item_data.to_dict()
                listings.append(listings_item)



        listing_id = self.listing_id

        airbnb_listing_id = self.airbnb_listing_id

        sync_category = self.sync_category

        retry_after = self.retry_after

        upstream: dict[str, Any] | Unset = UNSET
        if not isinstance(self.upstream, Unset):
            upstream = self.upstream.to_dict()

        tier = self.tier

        scope = self.scope

        limit = self.limit

        used = self.used

        resets_at: str | Unset = UNSET
        if not isinstance(self.resets_at, Unset):
            resets_at = self.resets_at.isoformat()

        spend_cap_usd = self.spend_cap_usd

        spent_usd = self.spent_usd

        billing_url = self.billing_url

        projected_monthly_requests = self.projected_monthly_requests

        upgrade: dict[str, Any] | Unset = UNSET
        if not isinstance(self.upgrade, Unset):
            upgrade = self.upgrade.to_dict()

        credits_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credits_, Unset):
            credits_ = self.credits_.to_dict()

        support: dict[str, Any] | Unset = UNSET
        if not isinstance(self.support, Unset):
            support = self.support.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "message": message,
            "fix": fix,
            "docs_url": docs_url,
            "request_id": request_id,
        })
        if field is not UNSET:
            field_dict["field"] = field
        if value_received is not UNSET:
            field_dict["value_received"] = value_received
        if valid_values is not UNSET:
            field_dict["valid_values"] = valid_values
        if valid_params is not UNSET:
            field_dict["validParams"] = valid_params
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if did_you_mean is not UNSET:
            field_dict["did_you_mean"] = did_you_mean
        if previous_code is not UNSET:
            field_dict["previous_code"] = previous_code
        if listing_ids is not UNSET:
            field_dict["listing_ids"] = listing_ids
        if listings is not UNSET:
            field_dict["listings"] = listings
        if listing_id is not UNSET:
            field_dict["listing_id"] = listing_id
        if airbnb_listing_id is not UNSET:
            field_dict["airbnb_listing_id"] = airbnb_listing_id
        if sync_category is not UNSET:
            field_dict["sync_category"] = sync_category
        if retry_after is not UNSET:
            field_dict["retry_after"] = retry_after
        if upstream is not UNSET:
            field_dict["upstream"] = upstream
        if tier is not UNSET:
            field_dict["tier"] = tier
        if scope is not UNSET:
            field_dict["scope"] = scope
        if limit is not UNSET:
            field_dict["limit"] = limit
        if used is not UNSET:
            field_dict["used"] = used
        if resets_at is not UNSET:
            field_dict["resets_at"] = resets_at
        if spend_cap_usd is not UNSET:
            field_dict["spend_cap_usd"] = spend_cap_usd
        if spent_usd is not UNSET:
            field_dict["spent_usd"] = spent_usd
        if billing_url is not UNSET:
            field_dict["billing_url"] = billing_url
        if projected_monthly_requests is not UNSET:
            field_dict["projected_monthly_requests"] = projected_monthly_requests
        if upgrade is not UNSET:
            field_dict["upgrade"] = upgrade
        if credits_ is not UNSET:
            field_dict["credits"] = credits_
        if support is not UNSET:
            field_dict["support"] = support

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_error_credits import ErrorErrorCredits
        from ..models.error_error_listings_item import ErrorErrorListingsItem
        from ..models.error_error_support import ErrorErrorSupport
        from ..models.error_error_upgrade import ErrorErrorUpgrade
        from ..models.error_error_upstream import ErrorErrorUpstream
        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message")

        fix = d.pop("fix")

        docs_url = d.pop("docs_url")

        request_id = d.pop("request_id")

        field = d.pop("field", UNSET)

        value_received = d.pop("value_received", UNSET)

        valid_values = cast(list[str], d.pop("valid_values", UNSET))


        valid_params = cast(list[str], d.pop("validParams", UNSET))


        endpoint = d.pop("endpoint", UNSET)

        did_you_mean = d.pop("did_you_mean", UNSET)

        previous_code = d.pop("previous_code", UNSET)

        listing_ids = cast(list[str], d.pop("listing_ids", UNSET))


        _listings = d.pop("listings", UNSET)
        listings: list[ErrorErrorListingsItem] | Unset = UNSET
        if _listings is not UNSET:
            listings = []
            for listings_item_data in _listings:
                listings_item = ErrorErrorListingsItem.from_dict(listings_item_data)



                listings.append(listings_item)


        listing_id = d.pop("listing_id", UNSET)

        airbnb_listing_id = d.pop("airbnb_listing_id", UNSET)

        sync_category = d.pop("sync_category", UNSET)

        retry_after = d.pop("retry_after", UNSET)

        _upstream = d.pop("upstream", UNSET)
        upstream: ErrorErrorUpstream | Unset
        if isinstance(_upstream,  Unset):
            upstream = UNSET
        else:
            upstream = ErrorErrorUpstream.from_dict(_upstream)




        tier = d.pop("tier", UNSET)

        scope = d.pop("scope", UNSET)

        limit = d.pop("limit", UNSET)

        used = d.pop("used", UNSET)

        _resets_at = d.pop("resets_at", UNSET)
        resets_at: datetime.datetime | Unset
        if isinstance(_resets_at,  Unset):
            resets_at = UNSET
        else:
            resets_at = isoparse(_resets_at)




        spend_cap_usd = d.pop("spend_cap_usd", UNSET)

        spent_usd = d.pop("spent_usd", UNSET)

        billing_url = d.pop("billing_url", UNSET)

        projected_monthly_requests = d.pop("projected_monthly_requests", UNSET)

        _upgrade = d.pop("upgrade", UNSET)
        upgrade: ErrorErrorUpgrade | Unset
        if isinstance(_upgrade,  Unset):
            upgrade = UNSET
        else:
            upgrade = ErrorErrorUpgrade.from_dict(_upgrade)




        _credits_ = d.pop("credits", UNSET)
        credits_: ErrorErrorCredits | Unset
        if isinstance(_credits_,  Unset):
            credits_ = UNSET
        else:
            credits_ = ErrorErrorCredits.from_dict(_credits_)




        _support = d.pop("support", UNSET)
        support: ErrorErrorSupport | Unset
        if isinstance(_support,  Unset):
            support = UNSET
        else:
            support = ErrorErrorSupport.from_dict(_support)




        error_error = cls(
            code=code,
            message=message,
            fix=fix,
            docs_url=docs_url,
            request_id=request_id,
            field=field,
            value_received=value_received,
            valid_values=valid_values,
            valid_params=valid_params,
            endpoint=endpoint,
            did_you_mean=did_you_mean,
            previous_code=previous_code,
            listing_ids=listing_ids,
            listings=listings,
            listing_id=listing_id,
            airbnb_listing_id=airbnb_listing_id,
            sync_category=sync_category,
            retry_after=retry_after,
            upstream=upstream,
            tier=tier,
            scope=scope,
            limit=limit,
            used=used,
            resets_at=resets_at,
            spend_cap_usd=spend_cap_usd,
            spent_usd=spent_usd,
            billing_url=billing_url,
            projected_monthly_requests=projected_monthly_requests,
            upgrade=upgrade,
            credits_=credits_,
            support=support,
        )


        error_error.additional_properties = d
        return error_error

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
