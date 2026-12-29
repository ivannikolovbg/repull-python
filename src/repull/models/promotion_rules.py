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
  from ..models.promotion_rules_blackout_dates_quota import PromotionRulesBlackoutDatesQuota
  from ..models.promotion_rules_booking_window import PromotionRulesBookingWindow
  from ..models.promotion_rules_last_minute import PromotionRulesLastMinute
  from ..models.promotion_rules_member_tiers import PromotionRulesMemberTiers
  from ..models.promotion_rules_stay_window import PromotionRulesStayWindow





T = TypeVar("T", bound="PromotionRules")



@_attrs_define
class PromotionRules:
    """ Which rules a type supports depends on the channel — see the catalog.

        Attributes:
            campaign (str | Unset): Booking.com campaigns: `black_friday`, `getaway`, `late_escape`, `early_year`.
            audience (str | Unset): `public`, `subscribers` (members only, at least 10%; on Expedia a `deal` with it is the
                member-only deal), `app`, `all` (app and mobile web), `packages` (Expedia: travellers booking the stay in a
                package with a flight or car), or a country id from the catalog (e.g. `united_kingdom_pos`).
            stay_window (PromotionRulesStayWindow | Unset):
            booking_window (PromotionRulesBookingWindow | Unset):
            last_minute (PromotionRulesLastMinute | Unset): Bookings made at most `value` days or hours before arrival.
                Expedia: `{"unit": "day", "value": 1–30}` is its last-minute deal, `{"unit": "hour", "value": 24}` its same-day
                deal.
            early_booker_days (int | Unset): Bookings made at least this many days before arrival. Expedia: 31–500 (1–30 is
                a `last_minute` deal).
            min_nights (int | Unset): Minimum nights. Expedia: 1–28.
            max_nights (int | Unset): Expedia only: maximum nights (1–28). Absent when the promotion has no maximum.
            member_tiers (PromotionRulesMemberTiers | Unset): Expedia member-only deal (`type: deal`, `audience:
                subscribers`): the discount per Expedia Group member tier, whole percents. Blue 10–73 (also `discount.percent`),
                Silver 11–74, Gold + Platinum 12–75; each tier higher than the one below. Send Blue alone (or `discountPercent`)
                for one discount for every member. `null` for a tier the deal does not set.
            non_refundable (bool | Unset):
            blackout_dates (list[datetime.date] | Unset): Airbnb top-rated guests and mobile-only discounts, as read (prefer
                the promotion’s top-level `blackoutDates`). Not taken on create — set them with `PATCH` and `blackoutDates: {
                add, remove }`.
            blackout_dates_quota (PromotionRulesBlackoutDatesQuota | Unset): Airbnb’s own quota answer. Prefer the
                promotion’s `blackoutQuota`, per year.
     """

    campaign: str | Unset = UNSET
    audience: str | Unset = UNSET
    stay_window: PromotionRulesStayWindow | Unset = UNSET
    booking_window: PromotionRulesBookingWindow | Unset = UNSET
    last_minute: PromotionRulesLastMinute | Unset = UNSET
    early_booker_days: int | Unset = UNSET
    min_nights: int | Unset = UNSET
    max_nights: int | Unset = UNSET
    member_tiers: PromotionRulesMemberTiers | Unset = UNSET
    non_refundable: bool | Unset = UNSET
    blackout_dates: list[datetime.date] | Unset = UNSET
    blackout_dates_quota: PromotionRulesBlackoutDatesQuota | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.promotion_rules_blackout_dates_quota import PromotionRulesBlackoutDatesQuota
        from ..models.promotion_rules_booking_window import PromotionRulesBookingWindow
        from ..models.promotion_rules_last_minute import PromotionRulesLastMinute
        from ..models.promotion_rules_member_tiers import PromotionRulesMemberTiers
        from ..models.promotion_rules_stay_window import PromotionRulesStayWindow
        campaign = self.campaign

        audience = self.audience

        stay_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stay_window, Unset):
            stay_window = self.stay_window.to_dict()

        booking_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking_window, Unset):
            booking_window = self.booking_window.to_dict()

        last_minute: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_minute, Unset):
            last_minute = self.last_minute.to_dict()

        early_booker_days = self.early_booker_days

        min_nights = self.min_nights

        max_nights = self.max_nights

        member_tiers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.member_tiers, Unset):
            member_tiers = self.member_tiers.to_dict()

        non_refundable = self.non_refundable

        blackout_dates: list[str] | Unset = UNSET
        if not isinstance(self.blackout_dates, Unset):
            blackout_dates = []
            for blackout_dates_item_data in self.blackout_dates:
                blackout_dates_item = blackout_dates_item_data.isoformat()
                blackout_dates.append(blackout_dates_item)



        blackout_dates_quota: dict[str, Any] | Unset = UNSET
        if not isinstance(self.blackout_dates_quota, Unset):
            blackout_dates_quota = self.blackout_dates_quota.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if campaign is not UNSET:
            field_dict["campaign"] = campaign
        if audience is not UNSET:
            field_dict["audience"] = audience
        if stay_window is not UNSET:
            field_dict["stayWindow"] = stay_window
        if booking_window is not UNSET:
            field_dict["bookingWindow"] = booking_window
        if last_minute is not UNSET:
            field_dict["lastMinute"] = last_minute
        if early_booker_days is not UNSET:
            field_dict["earlyBookerDays"] = early_booker_days
        if min_nights is not UNSET:
            field_dict["minNights"] = min_nights
        if max_nights is not UNSET:
            field_dict["maxNights"] = max_nights
        if member_tiers is not UNSET:
            field_dict["memberTiers"] = member_tiers
        if non_refundable is not UNSET:
            field_dict["nonRefundable"] = non_refundable
        if blackout_dates is not UNSET:
            field_dict["blackoutDates"] = blackout_dates
        if blackout_dates_quota is not UNSET:
            field_dict["blackoutDatesQuota"] = blackout_dates_quota

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.promotion_rules_blackout_dates_quota import PromotionRulesBlackoutDatesQuota
        from ..models.promotion_rules_booking_window import PromotionRulesBookingWindow
        from ..models.promotion_rules_last_minute import PromotionRulesLastMinute
        from ..models.promotion_rules_member_tiers import PromotionRulesMemberTiers
        from ..models.promotion_rules_stay_window import PromotionRulesStayWindow
        d = dict(src_dict)
        campaign = d.pop("campaign", UNSET)

        audience = d.pop("audience", UNSET)

        _stay_window = d.pop("stayWindow", UNSET)
        stay_window: PromotionRulesStayWindow | Unset
        if isinstance(_stay_window,  Unset):
            stay_window = UNSET
        else:
            stay_window = PromotionRulesStayWindow.from_dict(_stay_window)




        _booking_window = d.pop("bookingWindow", UNSET)
        booking_window: PromotionRulesBookingWindow | Unset
        if isinstance(_booking_window,  Unset):
            booking_window = UNSET
        else:
            booking_window = PromotionRulesBookingWindow.from_dict(_booking_window)




        _last_minute = d.pop("lastMinute", UNSET)
        last_minute: PromotionRulesLastMinute | Unset
        if isinstance(_last_minute,  Unset):
            last_minute = UNSET
        else:
            last_minute = PromotionRulesLastMinute.from_dict(_last_minute)




        early_booker_days = d.pop("earlyBookerDays", UNSET)

        min_nights = d.pop("minNights", UNSET)

        max_nights = d.pop("maxNights", UNSET)

        _member_tiers = d.pop("memberTiers", UNSET)
        member_tiers: PromotionRulesMemberTiers | Unset
        if isinstance(_member_tiers,  Unset):
            member_tiers = UNSET
        else:
            member_tiers = PromotionRulesMemberTiers.from_dict(_member_tiers)




        non_refundable = d.pop("nonRefundable", UNSET)

        _blackout_dates = d.pop("blackoutDates", UNSET)
        blackout_dates: list[datetime.date] | Unset = UNSET
        if _blackout_dates is not UNSET:
            blackout_dates = []
            for blackout_dates_item_data in _blackout_dates:
                blackout_dates_item = isoparse(blackout_dates_item_data).date()



                blackout_dates.append(blackout_dates_item)


        _blackout_dates_quota = d.pop("blackoutDatesQuota", UNSET)
        blackout_dates_quota: PromotionRulesBlackoutDatesQuota | Unset
        if isinstance(_blackout_dates_quota,  Unset):
            blackout_dates_quota = UNSET
        else:
            blackout_dates_quota = PromotionRulesBlackoutDatesQuota.from_dict(_blackout_dates_quota)




        promotion_rules = cls(
            campaign=campaign,
            audience=audience,
            stay_window=stay_window,
            booking_window=booking_window,
            last_minute=last_minute,
            early_booker_days=early_booker_days,
            min_nights=min_nights,
            max_nights=max_nights,
            member_tiers=member_tiers,
            non_refundable=non_refundable,
            blackout_dates=blackout_dates,
            blackout_dates_quota=blackout_dates_quota,
        )


        promotion_rules.additional_properties = d
        return promotion_rules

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
