from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.plan_notice_code import PlanNoticeCode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PlanNotice")



@_attrs_define
class PlanNotice:
    """ Added to the body of EVERY JSON response (success or error, except bare arrays and 5xx) while the workspace is
    connected to more listings than its plan lets it use — so a developer reading any payload, or an AI assistant
    relaying it, sees it. Connect keeps every listing it finds, but on a capped plan only as many as the plan allows are
    active; the rest are held back inactive and keep syncing. The same responses also carry the `X-Repull-Listings-Held-
    Back` and `X-Repull-Active-Listing-Limit` headers. All data for a held-back listing (reservations, messages,
    calendar, transactions, payouts, reviews) is hidden until it is activated. Using a held-back listing answers `403
    listing_inactive` with `reason: "plan_limit"`. Tell the user: they can see the held-back listings with `GET
    /v1/listings?status=all`, choose which are active with `POST /v1/listings/status`, or upgrade.

        Attributes:
            code (PlanNoticeCode): "listings_held_back": some connected listings are held inactive by the plan.
                "listings_over_plan": more listings are active than the plan includes (after a downgrade). Neither blocks any
                call.
            listings_held_back (int): Connected listings kept inactive because of the plan. Example: 40.
            active_listing_limit (int | None): The plan's cap on active listings. Example: 3.
            message (str):  Example: 40 more connected listings are held inactive because your plan allows 3 active
                listings. They stay connected and keep syncing. All data for listings above your plan's active-listing limit
                (reservations, messages, calendar, transactions, payouts, reviews) is hidden until they're activated. Upgrade to
                Starter ($99 a month, 10 listings included), then choose which listings to switch on: $5 a month per listing
                from the 11th to the 100th: https://repull.dev/dashboard/billing?upgrade=starter.
            fix (str):
            billing_url (str):  Example: https://repull.dev/dashboard/billing.
            active_listing_count (int | Unset): Active listings right now. Only when the code is "listings_over_plan".
                Example: 12.
            starter_listings (int | Unset): On a free plan: the listings Starter checkout bills today, the active ones
                across the plan's workspaces. Held-back listings are not included: upgrading does not switch them on. Example:
                3.
            starter_monthly_price (float | Unset): Starter's monthly price in USD for `starterListings` — exactly what
                checkout charges. Each listing switched on afterwards adds Starter's per-listing price ($5 a month from the 11th
                to the 100th). Present up to 100 connected listings; above that the message says how to ask for a plan. Example:
                99.
            checkout_url (str | Unset): Opens Starter checkout at `starterMonthlyPrice`. Present up to 100 listings.
                Example: https://repull.dev/dashboard/billing?upgrade=starter.
     """

    code: PlanNoticeCode
    listings_held_back: int
    active_listing_limit: int | None
    message: str
    fix: str
    billing_url: str
    active_listing_count: int | Unset = UNSET
    starter_listings: int | Unset = UNSET
    starter_monthly_price: float | Unset = UNSET
    checkout_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        listings_held_back = self.listings_held_back

        active_listing_limit: int | None
        active_listing_limit = self.active_listing_limit

        message = self.message

        fix = self.fix

        billing_url = self.billing_url

        active_listing_count = self.active_listing_count

        starter_listings = self.starter_listings

        starter_monthly_price = self.starter_monthly_price

        checkout_url = self.checkout_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "listingsHeldBack": listings_held_back,
            "activeListingLimit": active_listing_limit,
            "message": message,
            "fix": fix,
            "billingUrl": billing_url,
        })
        if active_listing_count is not UNSET:
            field_dict["activeListingCount"] = active_listing_count
        if starter_listings is not UNSET:
            field_dict["starterListings"] = starter_listings
        if starter_monthly_price is not UNSET:
            field_dict["starterMonthlyPrice"] = starter_monthly_price
        if checkout_url is not UNSET:
            field_dict["checkoutUrl"] = checkout_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = PlanNoticeCode(d.pop("code"))




        listings_held_back = d.pop("listingsHeldBack")

        def _parse_active_listing_limit(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        active_listing_limit = _parse_active_listing_limit(d.pop("activeListingLimit"))


        message = d.pop("message")

        fix = d.pop("fix")

        billing_url = d.pop("billingUrl")

        active_listing_count = d.pop("activeListingCount", UNSET)

        starter_listings = d.pop("starterListings", UNSET)

        starter_monthly_price = d.pop("starterMonthlyPrice", UNSET)

        checkout_url = d.pop("checkoutUrl", UNSET)

        plan_notice = cls(
            code=code,
            listings_held_back=listings_held_back,
            active_listing_limit=active_listing_limit,
            message=message,
            fix=fix,
            billing_url=billing_url,
            active_listing_count=active_listing_count,
            starter_listings=starter_listings,
            starter_monthly_price=starter_monthly_price,
            checkout_url=checkout_url,
        )


        plan_notice.additional_properties = d
        return plan_notice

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
