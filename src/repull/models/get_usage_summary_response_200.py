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
  from ..models.billing_notice import BillingNotice
  from ..models.get_usage_summary_response_200_breakdown_item import GetUsageSummaryResponse200BreakdownItem
  from ..models.get_usage_summary_response_200_credits import GetUsageSummaryResponse200Credits
  from ..models.get_usage_summary_response_200_limits import GetUsageSummaryResponse200Limits
  from ..models.get_usage_summary_response_200_remaining import GetUsageSummaryResponse200Remaining
  from ..models.get_usage_summary_response_200_status_distribution import GetUsageSummaryResponse200StatusDistribution
  from ..models.get_usage_summary_response_200_timeline_item import GetUsageSummaryResponse200TimelineItem
  from ..models.get_usage_summary_response_200_totals import GetUsageSummaryResponse200Totals
  from ..models.get_usage_summary_response_200_used import GetUsageSummaryResponse200Used
  from ..models.plan_notice import PlanNotice
  from ..models.spend_cap import SpendCap





T = TypeVar("T", bound="GetUsageSummaryResponse200")



@_attrs_define
class GetUsageSummaryResponse200:
    """ 
        Attributes:
            tier (str | Unset):
            limits (GetUsageSummaryResponse200Limits | Unset):
            used (GetUsageSummaryResponse200Used | Unset):
            remaining (GetUsageSummaryResponse200Remaining | Unset):
            credits_ (GetUsageSummaryResponse200Credits | Unset): Pay-as-you-go wallet. Requests beyond your plan's monthly
                quota keep being served while `active`, billed at `usdPer1000Requests`. Top up at
                https://repull.dev/dashboard/billing.
            spend_cap (SpendCap | Unset): Your monthly cap on API spend beyond the plan's included requests (billed from
                credits at $1 per 1,000). Once `spentUsd` reaches `monthlyCapUsd`, requests past the quota get `402
                spend_cap_reached` until the cap is raised or removed, or the month resets at `resetsAt`. Usage, billing,
                Connect and webhook deliveries are never blocked. Set it with `PUT /v1/usage/spend-cap` or in Dashboard →
                Billing. The account owner is emailed at 80% and 100% of the cap. The cap covers the account and all its sub-
                workspaces.
            daily_resets_at (datetime.datetime | Unset):
            resets_at (datetime.datetime | Unset):
            breakdown (list[GetUsageSummaryResponse200BreakdownItem] | Unset):
            timeline (list[GetUsageSummaryResponse200TimelineItem] | Unset):
            status_distribution (GetUsageSummaryResponse200StatusDistribution | Unset):
            totals (GetUsageSummaryResponse200Totals | Unset):
            range_ (str | Unset):
            plan_notice (PlanNotice | Unset): Added to the body of EVERY JSON response (success or error, except bare arrays
                and 5xx) while the workspace is connected to more listings than its plan lets it use — so a developer reading
                any payload, or an AI assistant relaying it, sees it. Connect keeps every listing it finds, but on a capped plan
                only as many as the plan allows are active; the rest are held back inactive and keep syncing. The same responses
                also carry the `X-Repull-Listings-Held-Back` and `X-Repull-Active-Listing-Limit` headers. All data for a held-
                back listing (reservations, messages, calendar, transactions, payouts, reviews) is hidden until it is activated.
                Using a held-back listing answers `403 listing_inactive` with `reason: "plan_limit"`. Tell the user: they can
                see the held-back listings with `GET /v1/listings?status=all`, choose which are active with `POST
                /v1/listings/status`, or upgrade.
            billing_notice (BillingNotice | Unset): Added to the body of every successful (2xx) JSON object response while
                the plan's last renewal payment failed (the subscription is past_due or unpaid). It never blocks a request: API
                access keeps working while Stripe retries the card. Tell the user: pay the invoice at `payUrl`, or update the
                card at `billingUrl`. It disappears once the invoice is paid.
     """

    tier: str | Unset = UNSET
    limits: GetUsageSummaryResponse200Limits | Unset = UNSET
    used: GetUsageSummaryResponse200Used | Unset = UNSET
    remaining: GetUsageSummaryResponse200Remaining | Unset = UNSET
    credits_: GetUsageSummaryResponse200Credits | Unset = UNSET
    spend_cap: SpendCap | Unset = UNSET
    daily_resets_at: datetime.datetime | Unset = UNSET
    resets_at: datetime.datetime | Unset = UNSET
    breakdown: list[GetUsageSummaryResponse200BreakdownItem] | Unset = UNSET
    timeline: list[GetUsageSummaryResponse200TimelineItem] | Unset = UNSET
    status_distribution: GetUsageSummaryResponse200StatusDistribution | Unset = UNSET
    totals: GetUsageSummaryResponse200Totals | Unset = UNSET
    range_: str | Unset = UNSET
    plan_notice: PlanNotice | Unset = UNSET
    billing_notice: BillingNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.billing_notice import BillingNotice
        from ..models.get_usage_summary_response_200_breakdown_item import GetUsageSummaryResponse200BreakdownItem
        from ..models.get_usage_summary_response_200_credits import GetUsageSummaryResponse200Credits
        from ..models.get_usage_summary_response_200_limits import GetUsageSummaryResponse200Limits
        from ..models.get_usage_summary_response_200_remaining import GetUsageSummaryResponse200Remaining
        from ..models.get_usage_summary_response_200_status_distribution import GetUsageSummaryResponse200StatusDistribution
        from ..models.get_usage_summary_response_200_timeline_item import GetUsageSummaryResponse200TimelineItem
        from ..models.get_usage_summary_response_200_totals import GetUsageSummaryResponse200Totals
        from ..models.get_usage_summary_response_200_used import GetUsageSummaryResponse200Used
        from ..models.plan_notice import PlanNotice
        from ..models.spend_cap import SpendCap
        tier = self.tier

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        used: dict[str, Any] | Unset = UNSET
        if not isinstance(self.used, Unset):
            used = self.used.to_dict()

        remaining: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remaining, Unset):
            remaining = self.remaining.to_dict()

        credits_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credits_, Unset):
            credits_ = self.credits_.to_dict()

        spend_cap: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spend_cap, Unset):
            spend_cap = self.spend_cap.to_dict()

        daily_resets_at: str | Unset = UNSET
        if not isinstance(self.daily_resets_at, Unset):
            daily_resets_at = self.daily_resets_at.isoformat()

        resets_at: str | Unset = UNSET
        if not isinstance(self.resets_at, Unset):
            resets_at = self.resets_at.isoformat()

        breakdown: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.breakdown, Unset):
            breakdown = []
            for breakdown_item_data in self.breakdown:
                breakdown_item = breakdown_item_data.to_dict()
                breakdown.append(breakdown_item)



        timeline: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.timeline, Unset):
            timeline = []
            for timeline_item_data in self.timeline:
                timeline_item = timeline_item_data.to_dict()
                timeline.append(timeline_item)



        status_distribution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status_distribution, Unset):
            status_distribution = self.status_distribution.to_dict()

        totals: dict[str, Any] | Unset = UNSET
        if not isinstance(self.totals, Unset):
            totals = self.totals.to_dict()

        range_ = self.range_

        plan_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plan_notice, Unset):
            plan_notice = self.plan_notice.to_dict()

        billing_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_notice, Unset):
            billing_notice = self.billing_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if tier is not UNSET:
            field_dict["tier"] = tier
        if limits is not UNSET:
            field_dict["limits"] = limits
        if used is not UNSET:
            field_dict["used"] = used
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if credits_ is not UNSET:
            field_dict["credits"] = credits_
        if spend_cap is not UNSET:
            field_dict["spendCap"] = spend_cap
        if daily_resets_at is not UNSET:
            field_dict["dailyResetsAt"] = daily_resets_at
        if resets_at is not UNSET:
            field_dict["resetsAt"] = resets_at
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown
        if timeline is not UNSET:
            field_dict["timeline"] = timeline
        if status_distribution is not UNSET:
            field_dict["statusDistribution"] = status_distribution
        if totals is not UNSET:
            field_dict["totals"] = totals
        if range_ is not UNSET:
            field_dict["range"] = range_
        if plan_notice is not UNSET:
            field_dict["planNotice"] = plan_notice
        if billing_notice is not UNSET:
            field_dict["billingNotice"] = billing_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.billing_notice import BillingNotice
        from ..models.get_usage_summary_response_200_breakdown_item import GetUsageSummaryResponse200BreakdownItem
        from ..models.get_usage_summary_response_200_credits import GetUsageSummaryResponse200Credits
        from ..models.get_usage_summary_response_200_limits import GetUsageSummaryResponse200Limits
        from ..models.get_usage_summary_response_200_remaining import GetUsageSummaryResponse200Remaining
        from ..models.get_usage_summary_response_200_status_distribution import GetUsageSummaryResponse200StatusDistribution
        from ..models.get_usage_summary_response_200_timeline_item import GetUsageSummaryResponse200TimelineItem
        from ..models.get_usage_summary_response_200_totals import GetUsageSummaryResponse200Totals
        from ..models.get_usage_summary_response_200_used import GetUsageSummaryResponse200Used
        from ..models.plan_notice import PlanNotice
        from ..models.spend_cap import SpendCap
        d = dict(src_dict)
        tier = d.pop("tier", UNSET)

        _limits = d.pop("limits", UNSET)
        limits: GetUsageSummaryResponse200Limits | Unset
        if isinstance(_limits,  Unset):
            limits = UNSET
        else:
            limits = GetUsageSummaryResponse200Limits.from_dict(_limits)




        _used = d.pop("used", UNSET)
        used: GetUsageSummaryResponse200Used | Unset
        if isinstance(_used,  Unset):
            used = UNSET
        else:
            used = GetUsageSummaryResponse200Used.from_dict(_used)




        _remaining = d.pop("remaining", UNSET)
        remaining: GetUsageSummaryResponse200Remaining | Unset
        if isinstance(_remaining,  Unset):
            remaining = UNSET
        else:
            remaining = GetUsageSummaryResponse200Remaining.from_dict(_remaining)




        _credits_ = d.pop("credits", UNSET)
        credits_: GetUsageSummaryResponse200Credits | Unset
        if isinstance(_credits_,  Unset):
            credits_ = UNSET
        else:
            credits_ = GetUsageSummaryResponse200Credits.from_dict(_credits_)




        _spend_cap = d.pop("spendCap", UNSET)
        spend_cap: SpendCap | Unset
        if isinstance(_spend_cap,  Unset):
            spend_cap = UNSET
        else:
            spend_cap = SpendCap.from_dict(_spend_cap)




        _daily_resets_at = d.pop("dailyResetsAt", UNSET)
        daily_resets_at: datetime.datetime | Unset
        if isinstance(_daily_resets_at,  Unset):
            daily_resets_at = UNSET
        else:
            daily_resets_at = isoparse(_daily_resets_at)




        _resets_at = d.pop("resetsAt", UNSET)
        resets_at: datetime.datetime | Unset
        if isinstance(_resets_at,  Unset):
            resets_at = UNSET
        else:
            resets_at = isoparse(_resets_at)




        _breakdown = d.pop("breakdown", UNSET)
        breakdown: list[GetUsageSummaryResponse200BreakdownItem] | Unset = UNSET
        if _breakdown is not UNSET:
            breakdown = []
            for breakdown_item_data in _breakdown:
                breakdown_item = GetUsageSummaryResponse200BreakdownItem.from_dict(breakdown_item_data)



                breakdown.append(breakdown_item)


        _timeline = d.pop("timeline", UNSET)
        timeline: list[GetUsageSummaryResponse200TimelineItem] | Unset = UNSET
        if _timeline is not UNSET:
            timeline = []
            for timeline_item_data in _timeline:
                timeline_item = GetUsageSummaryResponse200TimelineItem.from_dict(timeline_item_data)



                timeline.append(timeline_item)


        _status_distribution = d.pop("statusDistribution", UNSET)
        status_distribution: GetUsageSummaryResponse200StatusDistribution | Unset
        if isinstance(_status_distribution,  Unset):
            status_distribution = UNSET
        else:
            status_distribution = GetUsageSummaryResponse200StatusDistribution.from_dict(_status_distribution)




        _totals = d.pop("totals", UNSET)
        totals: GetUsageSummaryResponse200Totals | Unset
        if isinstance(_totals,  Unset):
            totals = UNSET
        else:
            totals = GetUsageSummaryResponse200Totals.from_dict(_totals)




        range_ = d.pop("range", UNSET)

        _plan_notice = d.pop("planNotice", UNSET)
        plan_notice: PlanNotice | Unset
        if isinstance(_plan_notice,  Unset):
            plan_notice = UNSET
        else:
            plan_notice = PlanNotice.from_dict(_plan_notice)




        _billing_notice = d.pop("billingNotice", UNSET)
        billing_notice: BillingNotice | Unset
        if isinstance(_billing_notice,  Unset):
            billing_notice = UNSET
        else:
            billing_notice = BillingNotice.from_dict(_billing_notice)




        get_usage_summary_response_200 = cls(
            tier=tier,
            limits=limits,
            used=used,
            remaining=remaining,
            credits_=credits_,
            spend_cap=spend_cap,
            daily_resets_at=daily_resets_at,
            resets_at=resets_at,
            breakdown=breakdown,
            timeline=timeline,
            status_distribution=status_distribution,
            totals=totals,
            range_=range_,
            plan_notice=plan_notice,
            billing_notice=billing_notice,
        )


        get_usage_summary_response_200.additional_properties = d
        return get_usage_summary_response_200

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
