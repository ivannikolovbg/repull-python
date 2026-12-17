from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_calendar_settings_body_min_nights_by_weekday_item import UpdateListingCalendarSettingsBodyMinNightsByWeekdayItem





T = TypeVar("T", bound="UpdateListingCalendarSettingsBody")



@_attrs_define
class UpdateListingCalendarSettingsBody:
    """ A partial change: a setting you do not send keeps the value Airbnb holds. Unknown fields are refused with `422`.

        Example:
            {'defaultMinNights': 2, 'advanceNoticeHours': 24, 'bookingWindowDays': 365}

        Attributes:
            default_min_nights (int | Unset):
            default_max_nights (int | Unset):
            allow_requests_above_max_nights (bool | Unset):
            advance_notice_hours (int | Unset): 0-24, 48, 72 or 168.
            allow_requests_inside_advance_notice (bool | Unset):
            booking_window_days (int | None | Unset): `null` = no limit.
            allow_requests_beyond_booking_window (bool | Unset):
            preparation_nights (int | Unset):
            check_in_days (list[int] | Unset):
            check_out_days (list[int] | Unset):
            min_nights_by_weekday (list[UpdateListingCalendarSettingsBodyMinNightsByWeekdayItem] | Unset): One entry per
                weekday. `[]` clears them.
     """

    default_min_nights: int | Unset = UNSET
    default_max_nights: int | Unset = UNSET
    allow_requests_above_max_nights: bool | Unset = UNSET
    advance_notice_hours: int | Unset = UNSET
    allow_requests_inside_advance_notice: bool | Unset = UNSET
    booking_window_days: int | None | Unset = UNSET
    allow_requests_beyond_booking_window: bool | Unset = UNSET
    preparation_nights: int | Unset = UNSET
    check_in_days: list[int] | Unset = UNSET
    check_out_days: list[int] | Unset = UNSET
    min_nights_by_weekday: list[UpdateListingCalendarSettingsBodyMinNightsByWeekdayItem] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_calendar_settings_body_min_nights_by_weekday_item import UpdateListingCalendarSettingsBodyMinNightsByWeekdayItem
        default_min_nights = self.default_min_nights

        default_max_nights = self.default_max_nights

        allow_requests_above_max_nights = self.allow_requests_above_max_nights

        advance_notice_hours = self.advance_notice_hours

        allow_requests_inside_advance_notice = self.allow_requests_inside_advance_notice

        booking_window_days: int | None | Unset
        if isinstance(self.booking_window_days, Unset):
            booking_window_days = UNSET
        else:
            booking_window_days = self.booking_window_days

        allow_requests_beyond_booking_window = self.allow_requests_beyond_booking_window

        preparation_nights = self.preparation_nights

        check_in_days: list[int] | Unset = UNSET
        if not isinstance(self.check_in_days, Unset):
            check_in_days = self.check_in_days



        check_out_days: list[int] | Unset = UNSET
        if not isinstance(self.check_out_days, Unset):
            check_out_days = self.check_out_days



        min_nights_by_weekday: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.min_nights_by_weekday, Unset):
            min_nights_by_weekday = []
            for min_nights_by_weekday_item_data in self.min_nights_by_weekday:
                min_nights_by_weekday_item = min_nights_by_weekday_item_data.to_dict()
                min_nights_by_weekday.append(min_nights_by_weekday_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if default_min_nights is not UNSET:
            field_dict["defaultMinNights"] = default_min_nights
        if default_max_nights is not UNSET:
            field_dict["defaultMaxNights"] = default_max_nights
        if allow_requests_above_max_nights is not UNSET:
            field_dict["allowRequestsAboveMaxNights"] = allow_requests_above_max_nights
        if advance_notice_hours is not UNSET:
            field_dict["advanceNoticeHours"] = advance_notice_hours
        if allow_requests_inside_advance_notice is not UNSET:
            field_dict["allowRequestsInsideAdvanceNotice"] = allow_requests_inside_advance_notice
        if booking_window_days is not UNSET:
            field_dict["bookingWindowDays"] = booking_window_days
        if allow_requests_beyond_booking_window is not UNSET:
            field_dict["allowRequestsBeyondBookingWindow"] = allow_requests_beyond_booking_window
        if preparation_nights is not UNSET:
            field_dict["preparationNights"] = preparation_nights
        if check_in_days is not UNSET:
            field_dict["checkInDays"] = check_in_days
        if check_out_days is not UNSET:
            field_dict["checkOutDays"] = check_out_days
        if min_nights_by_weekday is not UNSET:
            field_dict["minNightsByWeekday"] = min_nights_by_weekday

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_calendar_settings_body_min_nights_by_weekday_item import UpdateListingCalendarSettingsBodyMinNightsByWeekdayItem
        d = dict(src_dict)
        default_min_nights = d.pop("defaultMinNights", UNSET)

        default_max_nights = d.pop("defaultMaxNights", UNSET)

        allow_requests_above_max_nights = d.pop("allowRequestsAboveMaxNights", UNSET)

        advance_notice_hours = d.pop("advanceNoticeHours", UNSET)

        allow_requests_inside_advance_notice = d.pop("allowRequestsInsideAdvanceNotice", UNSET)

        def _parse_booking_window_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        booking_window_days = _parse_booking_window_days(d.pop("bookingWindowDays", UNSET))


        allow_requests_beyond_booking_window = d.pop("allowRequestsBeyondBookingWindow", UNSET)

        preparation_nights = d.pop("preparationNights", UNSET)

        check_in_days = cast(list[int], d.pop("checkInDays", UNSET))


        check_out_days = cast(list[int], d.pop("checkOutDays", UNSET))


        _min_nights_by_weekday = d.pop("minNightsByWeekday", UNSET)
        min_nights_by_weekday: list[UpdateListingCalendarSettingsBodyMinNightsByWeekdayItem] | Unset = UNSET
        if _min_nights_by_weekday is not UNSET:
            min_nights_by_weekday = []
            for min_nights_by_weekday_item_data in _min_nights_by_weekday:
                min_nights_by_weekday_item = UpdateListingCalendarSettingsBodyMinNightsByWeekdayItem.from_dict(min_nights_by_weekday_item_data)



                min_nights_by_weekday.append(min_nights_by_weekday_item)


        update_listing_calendar_settings_body = cls(
            default_min_nights=default_min_nights,
            default_max_nights=default_max_nights,
            allow_requests_above_max_nights=allow_requests_above_max_nights,
            advance_notice_hours=advance_notice_hours,
            allow_requests_inside_advance_notice=allow_requests_inside_advance_notice,
            booking_window_days=booking_window_days,
            allow_requests_beyond_booking_window=allow_requests_beyond_booking_window,
            preparation_nights=preparation_nights,
            check_in_days=check_in_days,
            check_out_days=check_out_days,
            min_nights_by_weekday=min_nights_by_weekday,
        )

        return update_listing_calendar_settings_body

