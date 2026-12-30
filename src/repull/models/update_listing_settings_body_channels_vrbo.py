from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_body_channels_vrbo_advance_notice_type_0 import UpdateListingSettingsBodyChannelsVrboAdvanceNoticeType0
  from ..models.update_listing_settings_body_channels_vrbo_booking_window_type_0 import UpdateListingSettingsBodyChannelsVrboBookingWindowType0
  from ..models.update_listing_settings_body_channels_vrbo_check_in_type_0 import UpdateListingSettingsBodyChannelsVrboCheckInType0
  from ..models.update_listing_settings_body_channels_vrbo_check_out_type_0 import UpdateListingSettingsBodyChannelsVrboCheckOutType0
  from ..models.update_listing_settings_body_channels_vrbo_instant_book_type_0 import UpdateListingSettingsBodyChannelsVrboInstantBookType0
  from ..models.update_listing_settings_body_channels_vrbo_preparation_time_type_0 import UpdateListingSettingsBodyChannelsVrboPreparationTimeType0
  from ..models.update_listing_settings_body_channels_vrbo_same_day_cutoff_type_0 import UpdateListingSettingsBodyChannelsVrboSameDayCutoffType0





T = TypeVar("T", bound="UpdateListingSettingsBodyChannelsVrbo")



@_attrs_define
class UpdateListingSettingsBodyChannelsVrbo:
    """ Settings for this channel only. They win over the top-level values for this channel. On Booking.com, `null` for
    `advanceNotice` or `bookingWindow` removes the Booking.com value, so Booking.com follows the listing again.

        Attributes:
            advance_notice (None | Unset | UpdateListingSettingsBodyChannelsVrboAdvanceNoticeType0): How much notice a
                booking needs. Airbnb: its advance notice (0-24, 48, 72 or 168 hours, counted back from 11:59 PM on the check-in
                day). Booking.com: the minimum advance reservation (0-8640 hours).
            booking_window (None | Unset | UpdateListingSettingsBodyChannelsVrboBookingWindowType0): How far ahead guests
                may book. Send `days`, or `unlimited: true` (Airbnb only). Airbnb: 0-1125 days. Booking.com: the maximum advance
                reservation, 1-360 days.
            instant_book (None | Unset | UpdateListingSettingsBodyChannelsVrboInstantBookType0): Airbnb only. `true` turns
                Instant Book on for every guest, `false` makes the listing request-to-book. To limit Instant Book to guests with
                a good track record, use `PUT /v1/channels/airbnb/listings/{id}/booking-settings`. Every Booking.com booking is
                instant.
            preparation_time (None | Unset | UpdateListingSettingsBodyChannelsVrboPreparationTimeType0): Airbnb only: nights
                blocked between two stays (0, 1 or 2).
            check_in (None | Unset | UpdateListingSettingsBodyChannelsVrboCheckInType0): Airbnb and Expedia: the check-in
                window, hours of the day (0-23), or `FLEXIBLE` (Airbnb only). `start` must be earlier than `end`. On Expedia it
                is the property's check-in time, shared by every unit.
            check_out (None | Unset | UpdateListingSettingsBodyChannelsVrboCheckOutType0): Airbnb and Expedia: the check-out
                time, an hour of the day (0-23). On Expedia it is the property's check-out time, shared by every unit.
            same_day_cutoff (None | Unset | UpdateListingSettingsBodyChannelsVrboSameDayCutoffType0): The same-day booking
                cut-off: guests can book a stay starting today until this time. **Expedia**: Partner Central's same-day booking
                cut-off (any minute, `same_day` or `next_day`; the property's, shared by every unit). **Airbnb**: its advance
                notice, whole hours counted back from midnight ending the check-in day (`20:00` = 4 hours; `next_day` only as
                midnight). **Booking.com**: the minimum advance reservation, counted back from 24:00 of the stay date (`20:00` =
                `4H`; whole hours). On Airbnb and Booking.com it is the same setting as `advanceNotice`, so sending both for one
                channel refuses `sameDayCutoff` there (`conflicting_settings`). A value a channel cannot hold is refused for
                that channel (`value_not_supported`), never rounded. On Booking.com the cut-off is written as ONE minimum
                advance reservation to every rate plan sold on the room (derived rates follow their parent), replacing any per-
                rate values set in the Extranet. A top-level `sameDayCutoff` replaces a longer advance notice on Airbnb and
                Booking.com: a listing with 48 hours of notice gets 4 hours from `{"time": "20:00"}`, and its same-day bookings
                open; send it as `channels.expedia.sameDayCutoff` to change Expedia only. Vrbo: not supported yet.
     """

    advance_notice: None | Unset | UpdateListingSettingsBodyChannelsVrboAdvanceNoticeType0 = UNSET
    booking_window: None | Unset | UpdateListingSettingsBodyChannelsVrboBookingWindowType0 = UNSET
    instant_book: None | Unset | UpdateListingSettingsBodyChannelsVrboInstantBookType0 = UNSET
    preparation_time: None | Unset | UpdateListingSettingsBodyChannelsVrboPreparationTimeType0 = UNSET
    check_in: None | Unset | UpdateListingSettingsBodyChannelsVrboCheckInType0 = UNSET
    check_out: None | Unset | UpdateListingSettingsBodyChannelsVrboCheckOutType0 = UNSET
    same_day_cutoff: None | Unset | UpdateListingSettingsBodyChannelsVrboSameDayCutoffType0 = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_body_channels_vrbo_advance_notice_type_0 import UpdateListingSettingsBodyChannelsVrboAdvanceNoticeType0
        from ..models.update_listing_settings_body_channels_vrbo_booking_window_type_0 import UpdateListingSettingsBodyChannelsVrboBookingWindowType0
        from ..models.update_listing_settings_body_channels_vrbo_check_in_type_0 import UpdateListingSettingsBodyChannelsVrboCheckInType0
        from ..models.update_listing_settings_body_channels_vrbo_check_out_type_0 import UpdateListingSettingsBodyChannelsVrboCheckOutType0
        from ..models.update_listing_settings_body_channels_vrbo_instant_book_type_0 import UpdateListingSettingsBodyChannelsVrboInstantBookType0
        from ..models.update_listing_settings_body_channels_vrbo_preparation_time_type_0 import UpdateListingSettingsBodyChannelsVrboPreparationTimeType0
        from ..models.update_listing_settings_body_channels_vrbo_same_day_cutoff_type_0 import UpdateListingSettingsBodyChannelsVrboSameDayCutoffType0
        advance_notice: dict[str, Any] | None | Unset
        if isinstance(self.advance_notice, Unset):
            advance_notice = UNSET
        elif isinstance(self.advance_notice, UpdateListingSettingsBodyChannelsVrboAdvanceNoticeType0):
            advance_notice = self.advance_notice.to_dict()
        else:
            advance_notice = self.advance_notice

        booking_window: dict[str, Any] | None | Unset
        if isinstance(self.booking_window, Unset):
            booking_window = UNSET
        elif isinstance(self.booking_window, UpdateListingSettingsBodyChannelsVrboBookingWindowType0):
            booking_window = self.booking_window.to_dict()
        else:
            booking_window = self.booking_window

        instant_book: dict[str, Any] | None | Unset
        if isinstance(self.instant_book, Unset):
            instant_book = UNSET
        elif isinstance(self.instant_book, UpdateListingSettingsBodyChannelsVrboInstantBookType0):
            instant_book = self.instant_book.to_dict()
        else:
            instant_book = self.instant_book

        preparation_time: dict[str, Any] | None | Unset
        if isinstance(self.preparation_time, Unset):
            preparation_time = UNSET
        elif isinstance(self.preparation_time, UpdateListingSettingsBodyChannelsVrboPreparationTimeType0):
            preparation_time = self.preparation_time.to_dict()
        else:
            preparation_time = self.preparation_time

        check_in: dict[str, Any] | None | Unset
        if isinstance(self.check_in, Unset):
            check_in = UNSET
        elif isinstance(self.check_in, UpdateListingSettingsBodyChannelsVrboCheckInType0):
            check_in = self.check_in.to_dict()
        else:
            check_in = self.check_in

        check_out: dict[str, Any] | None | Unset
        if isinstance(self.check_out, Unset):
            check_out = UNSET
        elif isinstance(self.check_out, UpdateListingSettingsBodyChannelsVrboCheckOutType0):
            check_out = self.check_out.to_dict()
        else:
            check_out = self.check_out

        same_day_cutoff: dict[str, Any] | None | Unset
        if isinstance(self.same_day_cutoff, Unset):
            same_day_cutoff = UNSET
        elif isinstance(self.same_day_cutoff, UpdateListingSettingsBodyChannelsVrboSameDayCutoffType0):
            same_day_cutoff = self.same_day_cutoff.to_dict()
        else:
            same_day_cutoff = self.same_day_cutoff


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if advance_notice is not UNSET:
            field_dict["advanceNotice"] = advance_notice
        if booking_window is not UNSET:
            field_dict["bookingWindow"] = booking_window
        if instant_book is not UNSET:
            field_dict["instantBook"] = instant_book
        if preparation_time is not UNSET:
            field_dict["preparationTime"] = preparation_time
        if check_in is not UNSET:
            field_dict["checkIn"] = check_in
        if check_out is not UNSET:
            field_dict["checkOut"] = check_out
        if same_day_cutoff is not UNSET:
            field_dict["sameDayCutoff"] = same_day_cutoff

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_body_channels_vrbo_advance_notice_type_0 import UpdateListingSettingsBodyChannelsVrboAdvanceNoticeType0
        from ..models.update_listing_settings_body_channels_vrbo_booking_window_type_0 import UpdateListingSettingsBodyChannelsVrboBookingWindowType0
        from ..models.update_listing_settings_body_channels_vrbo_check_in_type_0 import UpdateListingSettingsBodyChannelsVrboCheckInType0
        from ..models.update_listing_settings_body_channels_vrbo_check_out_type_0 import UpdateListingSettingsBodyChannelsVrboCheckOutType0
        from ..models.update_listing_settings_body_channels_vrbo_instant_book_type_0 import UpdateListingSettingsBodyChannelsVrboInstantBookType0
        from ..models.update_listing_settings_body_channels_vrbo_preparation_time_type_0 import UpdateListingSettingsBodyChannelsVrboPreparationTimeType0
        from ..models.update_listing_settings_body_channels_vrbo_same_day_cutoff_type_0 import UpdateListingSettingsBodyChannelsVrboSameDayCutoffType0
        d = dict(src_dict)
        def _parse_advance_notice(data: object) -> None | Unset | UpdateListingSettingsBodyChannelsVrboAdvanceNoticeType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                advance_notice_type_0 = UpdateListingSettingsBodyChannelsVrboAdvanceNoticeType0.from_dict(data)



                return advance_notice_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateListingSettingsBodyChannelsVrboAdvanceNoticeType0, data)

        advance_notice = _parse_advance_notice(d.pop("advanceNotice", UNSET))


        def _parse_booking_window(data: object) -> None | Unset | UpdateListingSettingsBodyChannelsVrboBookingWindowType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                booking_window_type_0 = UpdateListingSettingsBodyChannelsVrboBookingWindowType0.from_dict(data)



                return booking_window_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateListingSettingsBodyChannelsVrboBookingWindowType0, data)

        booking_window = _parse_booking_window(d.pop("bookingWindow", UNSET))


        def _parse_instant_book(data: object) -> None | Unset | UpdateListingSettingsBodyChannelsVrboInstantBookType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                instant_book_type_0 = UpdateListingSettingsBodyChannelsVrboInstantBookType0.from_dict(data)



                return instant_book_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateListingSettingsBodyChannelsVrboInstantBookType0, data)

        instant_book = _parse_instant_book(d.pop("instantBook", UNSET))


        def _parse_preparation_time(data: object) -> None | Unset | UpdateListingSettingsBodyChannelsVrboPreparationTimeType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                preparation_time_type_0 = UpdateListingSettingsBodyChannelsVrboPreparationTimeType0.from_dict(data)



                return preparation_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateListingSettingsBodyChannelsVrboPreparationTimeType0, data)

        preparation_time = _parse_preparation_time(d.pop("preparationTime", UNSET))


        def _parse_check_in(data: object) -> None | Unset | UpdateListingSettingsBodyChannelsVrboCheckInType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                check_in_type_0 = UpdateListingSettingsBodyChannelsVrboCheckInType0.from_dict(data)



                return check_in_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateListingSettingsBodyChannelsVrboCheckInType0, data)

        check_in = _parse_check_in(d.pop("checkIn", UNSET))


        def _parse_check_out(data: object) -> None | Unset | UpdateListingSettingsBodyChannelsVrboCheckOutType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                check_out_type_0 = UpdateListingSettingsBodyChannelsVrboCheckOutType0.from_dict(data)



                return check_out_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateListingSettingsBodyChannelsVrboCheckOutType0, data)

        check_out = _parse_check_out(d.pop("checkOut", UNSET))


        def _parse_same_day_cutoff(data: object) -> None | Unset | UpdateListingSettingsBodyChannelsVrboSameDayCutoffType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                same_day_cutoff_type_0 = UpdateListingSettingsBodyChannelsVrboSameDayCutoffType0.from_dict(data)



                return same_day_cutoff_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateListingSettingsBodyChannelsVrboSameDayCutoffType0, data)

        same_day_cutoff = _parse_same_day_cutoff(d.pop("sameDayCutoff", UNSET))


        update_listing_settings_body_channels_vrbo = cls(
            advance_notice=advance_notice,
            booking_window=booking_window,
            instant_book=instant_book,
            preparation_time=preparation_time,
            check_in=check_in,
            check_out=check_out,
            same_day_cutoff=same_day_cutoff,
        )

        return update_listing_settings_body_channels_vrbo

