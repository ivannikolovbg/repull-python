from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_calendar_settings_response_200_channel import GetListingCalendarSettingsResponse200Channel
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_listing_calendar_settings_response_200_min_nights_by_weekday_type_0_item import GetListingCalendarSettingsResponse200MinNightsByWeekdayType0Item
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetListingCalendarSettingsResponse200")



@_attrs_define
class GetListingCalendarSettingsResponse200:
    """ 
        Attributes:
            listing_id (str | Unset):  Example: 12345.
            channel (GetListingCalendarSettingsResponse200Channel | Unset): The channel these settings belong to.
            default_min_nights (int | None | Unset): Shortest stay, in nights, unless a date sets its own. Example: 2.
            default_max_nights (int | None | Unset): Longest stay, in nights, unless a date sets its own. Example: 30.
            allow_requests_above_max_nights (bool | None | Unset): Whether guests may still request a stay longer than
                `defaultMaxNights`.
            advance_notice_hours (int | None | Unset): Notice a booking needs: 0-24, 48, 72 or 168 hours. Airbnb counts it
                back from 11:59 PM on the check-in day in the listing's time zone, so 0-23 is a same-day cutoff (`3` = same-day
                bookings until 9 PM); 24 and above means no same-day bookings. Example: 24.
            allow_requests_inside_advance_notice (bool | None | Unset): Whether guests may still request to book inside the
                notice period.
            booking_window_days (int | None | Unset): How far ahead guests may book, in days. `null` when there is no limit
                (`bookingWindowUnlimited: true`) or none is stored. Example: 365.
            booking_window_unlimited (bool | None | Unset):
            allow_requests_beyond_booking_window (bool | None | Unset): Whether guests may request dates beyond the booking
                window.
            preparation_nights (int | None | Unset): Nights blocked before and after each stay.
            check_in_days (list[int] | None | Unset): Weekdays a stay may start on. All seven = any day.
            check_out_days (list[int] | None | Unset): Weekdays a stay may end on. All seven = any day.
            min_nights_by_weekday (list[GetListingCalendarSettingsResponse200MinNightsByWeekdayType0Item] | None | Unset):
                Minimum stay for stays starting on a given weekday. Example: [{'day': 5, 'minNights': 2}, {'day': 6,
                'minNights': 2}].
            updated_at (datetime.datetime | None | Unset): When Repull last stored these settings.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    listing_id: str | Unset = UNSET
    channel: GetListingCalendarSettingsResponse200Channel | Unset = UNSET
    default_min_nights: int | None | Unset = UNSET
    default_max_nights: int | None | Unset = UNSET
    allow_requests_above_max_nights: bool | None | Unset = UNSET
    advance_notice_hours: int | None | Unset = UNSET
    allow_requests_inside_advance_notice: bool | None | Unset = UNSET
    booking_window_days: int | None | Unset = UNSET
    booking_window_unlimited: bool | None | Unset = UNSET
    allow_requests_beyond_booking_window: bool | None | Unset = UNSET
    preparation_nights: int | None | Unset = UNSET
    check_in_days: list[int] | None | Unset = UNSET
    check_out_days: list[int] | None | Unset = UNSET
    min_nights_by_weekday: list[GetListingCalendarSettingsResponse200MinNightsByWeekdayType0Item] | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_calendar_settings_response_200_min_nights_by_weekday_type_0_item import GetListingCalendarSettingsResponse200MinNightsByWeekdayType0Item
        from ..models.import_notice import ImportNotice
        listing_id = self.listing_id

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        default_min_nights: int | None | Unset
        if isinstance(self.default_min_nights, Unset):
            default_min_nights = UNSET
        else:
            default_min_nights = self.default_min_nights

        default_max_nights: int | None | Unset
        if isinstance(self.default_max_nights, Unset):
            default_max_nights = UNSET
        else:
            default_max_nights = self.default_max_nights

        allow_requests_above_max_nights: bool | None | Unset
        if isinstance(self.allow_requests_above_max_nights, Unset):
            allow_requests_above_max_nights = UNSET
        else:
            allow_requests_above_max_nights = self.allow_requests_above_max_nights

        advance_notice_hours: int | None | Unset
        if isinstance(self.advance_notice_hours, Unset):
            advance_notice_hours = UNSET
        else:
            advance_notice_hours = self.advance_notice_hours

        allow_requests_inside_advance_notice: bool | None | Unset
        if isinstance(self.allow_requests_inside_advance_notice, Unset):
            allow_requests_inside_advance_notice = UNSET
        else:
            allow_requests_inside_advance_notice = self.allow_requests_inside_advance_notice

        booking_window_days: int | None | Unset
        if isinstance(self.booking_window_days, Unset):
            booking_window_days = UNSET
        else:
            booking_window_days = self.booking_window_days

        booking_window_unlimited: bool | None | Unset
        if isinstance(self.booking_window_unlimited, Unset):
            booking_window_unlimited = UNSET
        else:
            booking_window_unlimited = self.booking_window_unlimited

        allow_requests_beyond_booking_window: bool | None | Unset
        if isinstance(self.allow_requests_beyond_booking_window, Unset):
            allow_requests_beyond_booking_window = UNSET
        else:
            allow_requests_beyond_booking_window = self.allow_requests_beyond_booking_window

        preparation_nights: int | None | Unset
        if isinstance(self.preparation_nights, Unset):
            preparation_nights = UNSET
        else:
            preparation_nights = self.preparation_nights

        check_in_days: list[int] | None | Unset
        if isinstance(self.check_in_days, Unset):
            check_in_days = UNSET
        elif isinstance(self.check_in_days, list):
            check_in_days = self.check_in_days


        else:
            check_in_days = self.check_in_days

        check_out_days: list[int] | None | Unset
        if isinstance(self.check_out_days, Unset):
            check_out_days = UNSET
        elif isinstance(self.check_out_days, list):
            check_out_days = self.check_out_days


        else:
            check_out_days = self.check_out_days

        min_nights_by_weekday: list[dict[str, Any]] | None | Unset
        if isinstance(self.min_nights_by_weekday, Unset):
            min_nights_by_weekday = UNSET
        elif isinstance(self.min_nights_by_weekday, list):
            min_nights_by_weekday = []
            for min_nights_by_weekday_type_0_item_data in self.min_nights_by_weekday:
                min_nights_by_weekday_type_0_item = min_nights_by_weekday_type_0_item_data.to_dict()
                min_nights_by_weekday.append(min_nights_by_weekday_type_0_item)


        else:
            min_nights_by_weekday = self.min_nights_by_weekday

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if channel is not UNSET:
            field_dict["channel"] = channel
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
        if booking_window_unlimited is not UNSET:
            field_dict["bookingWindowUnlimited"] = booking_window_unlimited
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
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_calendar_settings_response_200_min_nights_by_weekday_type_0_item import GetListingCalendarSettingsResponse200MinNightsByWeekdayType0Item
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        _channel = d.pop("channel", UNSET)
        channel: GetListingCalendarSettingsResponse200Channel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = GetListingCalendarSettingsResponse200Channel(_channel)




        def _parse_default_min_nights(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_min_nights = _parse_default_min_nights(d.pop("defaultMinNights", UNSET))


        def _parse_default_max_nights(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_max_nights = _parse_default_max_nights(d.pop("defaultMaxNights", UNSET))


        def _parse_allow_requests_above_max_nights(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_requests_above_max_nights = _parse_allow_requests_above_max_nights(d.pop("allowRequestsAboveMaxNights", UNSET))


        def _parse_advance_notice_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        advance_notice_hours = _parse_advance_notice_hours(d.pop("advanceNoticeHours", UNSET))


        def _parse_allow_requests_inside_advance_notice(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_requests_inside_advance_notice = _parse_allow_requests_inside_advance_notice(d.pop("allowRequestsInsideAdvanceNotice", UNSET))


        def _parse_booking_window_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        booking_window_days = _parse_booking_window_days(d.pop("bookingWindowDays", UNSET))


        def _parse_booking_window_unlimited(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        booking_window_unlimited = _parse_booking_window_unlimited(d.pop("bookingWindowUnlimited", UNSET))


        def _parse_allow_requests_beyond_booking_window(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_requests_beyond_booking_window = _parse_allow_requests_beyond_booking_window(d.pop("allowRequestsBeyondBookingWindow", UNSET))


        def _parse_preparation_nights(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        preparation_nights = _parse_preparation_nights(d.pop("preparationNights", UNSET))


        def _parse_check_in_days(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                check_in_days_type_0 = cast(list[int], data)

                return check_in_days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        check_in_days = _parse_check_in_days(d.pop("checkInDays", UNSET))


        def _parse_check_out_days(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                check_out_days_type_0 = cast(list[int], data)

                return check_out_days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        check_out_days = _parse_check_out_days(d.pop("checkOutDays", UNSET))


        def _parse_min_nights_by_weekday(data: object) -> list[GetListingCalendarSettingsResponse200MinNightsByWeekdayType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                min_nights_by_weekday_type_0 = []
                _min_nights_by_weekday_type_0 = data
                for min_nights_by_weekday_type_0_item_data in (_min_nights_by_weekday_type_0):
                    min_nights_by_weekday_type_0_item = GetListingCalendarSettingsResponse200MinNightsByWeekdayType0Item.from_dict(min_nights_by_weekday_type_0_item_data)



                    min_nights_by_weekday_type_0.append(min_nights_by_weekday_type_0_item)

                return min_nights_by_weekday_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetListingCalendarSettingsResponse200MinNightsByWeekdayType0Item] | None | Unset, data)

        min_nights_by_weekday = _parse_min_nights_by_weekday(d.pop("minNightsByWeekday", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = isoparse(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_listing_calendar_settings_response_200 = cls(
            listing_id=listing_id,
            channel=channel,
            default_min_nights=default_min_nights,
            default_max_nights=default_max_nights,
            allow_requests_above_max_nights=allow_requests_above_max_nights,
            advance_notice_hours=advance_notice_hours,
            allow_requests_inside_advance_notice=allow_requests_inside_advance_notice,
            booking_window_days=booking_window_days,
            booking_window_unlimited=booking_window_unlimited,
            allow_requests_beyond_booking_window=allow_requests_beyond_booking_window,
            preparation_nights=preparation_nights,
            check_in_days=check_in_days,
            check_out_days=check_out_days,
            min_nights_by_weekday=min_nights_by_weekday,
            updated_at=updated_at,
            import_notice=import_notice,
        )


        get_listing_calendar_settings_response_200.additional_properties = d
        return get_listing_calendar_settings_response_200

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
