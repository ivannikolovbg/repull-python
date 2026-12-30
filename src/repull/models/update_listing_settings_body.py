from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_body_advance_notice import UpdateListingSettingsBodyAdvanceNotice
  from ..models.update_listing_settings_body_booking_window import UpdateListingSettingsBodyBookingWindow
  from ..models.update_listing_settings_body_channels import UpdateListingSettingsBodyChannels
  from ..models.update_listing_settings_body_check_in import UpdateListingSettingsBodyCheckIn
  from ..models.update_listing_settings_body_check_out import UpdateListingSettingsBodyCheckOut
  from ..models.update_listing_settings_body_instant_book import UpdateListingSettingsBodyInstantBook
  from ..models.update_listing_settings_body_preparation_time import UpdateListingSettingsBodyPreparationTime
  from ..models.update_listing_settings_body_same_day_cutoff import UpdateListingSettingsBodySameDayCutoff





T = TypeVar("T", bound="UpdateListingSettingsBody")



@_attrs_define
class UpdateListingSettingsBody:
    """ A partial change: a setting you do not send is left as it is. Top-level settings go to every connected channel that
    has them; `channels.<channel>` sets them for one channel. Unknown fields are refused with `422`.

        Example:
            {'advanceNotice': {'hours': 24}, 'channels': {'booking': {'bookingWindow': {'days': 360}}}}

        Attributes:
            advance_notice (UpdateListingSettingsBodyAdvanceNotice | Unset): How much notice a booking needs. Airbnb: its
                advance notice (0-24, 48, 72 or 168 hours, counted back from 11:59 PM on the check-in day). Booking.com: the
                minimum advance reservation (0-8640 hours).
            booking_window (UpdateListingSettingsBodyBookingWindow | Unset): How far ahead guests may book. Send `days`, or
                `unlimited: true` (Airbnb only). Airbnb: 0-1125 days. Booking.com: the maximum advance reservation, 1-360 days.
            instant_book (UpdateListingSettingsBodyInstantBook | Unset): Airbnb only. `true` turns Instant Book on for every
                guest, `false` makes the listing request-to-book. To limit Instant Book to guests with a good track record, use
                `PUT /v1/channels/airbnb/listings/{id}/booking-settings`. Every Booking.com booking is instant.
            preparation_time (UpdateListingSettingsBodyPreparationTime | Unset): Airbnb only: nights blocked between two
                stays (0, 1 or 2).
            check_in (UpdateListingSettingsBodyCheckIn | Unset): Airbnb and Expedia: the check-in window, hours of the day
                (0-23), or `FLEXIBLE` (Airbnb only). `start` must be earlier than `end`. On Expedia it is the property's check-
                in time, shared by every unit.
            check_out (UpdateListingSettingsBodyCheckOut | Unset): Airbnb and Expedia: the check-out time, an hour of the
                day (0-23). On Expedia it is the property's check-out time, shared by every unit.
            same_day_cutoff (UpdateListingSettingsBodySameDayCutoff | Unset): The same-day booking cut-off: guests can book
                a stay starting today until this time. **Expedia**: Partner Central's same-day booking cut-off (any minute,
                `same_day` or `next_day`; the property's, shared by every unit). **Airbnb**: its advance notice, whole hours
                counted back from midnight ending the check-in day (`20:00` = 4 hours; `next_day` only as midnight).
                **Booking.com**: the minimum advance reservation, counted back from 24:00 of the stay date (`20:00` = `4H`;
                whole hours). On Airbnb and Booking.com it is the same setting as `advanceNotice`, so sending both for one
                channel refuses `sameDayCutoff` there (`conflicting_settings`). A value a channel cannot hold is refused for
                that channel (`value_not_supported`), never rounded. On Booking.com the cut-off is written as ONE minimum
                advance reservation to every rate plan sold on the room (derived rates follow their parent), replacing any per-
                rate values set in the Extranet. A top-level `sameDayCutoff` replaces a longer advance notice on Airbnb and
                Booking.com: a listing with 48 hours of notice gets 4 hours from `{"time": "20:00"}`, and its same-day bookings
                open; send it as `channels.expedia.sameDayCutoff` to change Expedia only. Vrbo: not supported yet.
            channels (UpdateListingSettingsBodyChannels | Unset):
     """

    advance_notice: UpdateListingSettingsBodyAdvanceNotice | Unset = UNSET
    booking_window: UpdateListingSettingsBodyBookingWindow | Unset = UNSET
    instant_book: UpdateListingSettingsBodyInstantBook | Unset = UNSET
    preparation_time: UpdateListingSettingsBodyPreparationTime | Unset = UNSET
    check_in: UpdateListingSettingsBodyCheckIn | Unset = UNSET
    check_out: UpdateListingSettingsBodyCheckOut | Unset = UNSET
    same_day_cutoff: UpdateListingSettingsBodySameDayCutoff | Unset = UNSET
    channels: UpdateListingSettingsBodyChannels | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_body_advance_notice import UpdateListingSettingsBodyAdvanceNotice
        from ..models.update_listing_settings_body_booking_window import UpdateListingSettingsBodyBookingWindow
        from ..models.update_listing_settings_body_channels import UpdateListingSettingsBodyChannels
        from ..models.update_listing_settings_body_check_in import UpdateListingSettingsBodyCheckIn
        from ..models.update_listing_settings_body_check_out import UpdateListingSettingsBodyCheckOut
        from ..models.update_listing_settings_body_instant_book import UpdateListingSettingsBodyInstantBook
        from ..models.update_listing_settings_body_preparation_time import UpdateListingSettingsBodyPreparationTime
        from ..models.update_listing_settings_body_same_day_cutoff import UpdateListingSettingsBodySameDayCutoff
        advance_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.advance_notice, Unset):
            advance_notice = self.advance_notice.to_dict()

        booking_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking_window, Unset):
            booking_window = self.booking_window.to_dict()

        instant_book: dict[str, Any] | Unset = UNSET
        if not isinstance(self.instant_book, Unset):
            instant_book = self.instant_book.to_dict()

        preparation_time: dict[str, Any] | Unset = UNSET
        if not isinstance(self.preparation_time, Unset):
            preparation_time = self.preparation_time.to_dict()

        check_in: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_in, Unset):
            check_in = self.check_in.to_dict()

        check_out: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_out, Unset):
            check_out = self.check_out.to_dict()

        same_day_cutoff: dict[str, Any] | Unset = UNSET
        if not isinstance(self.same_day_cutoff, Unset):
            same_day_cutoff = self.same_day_cutoff.to_dict()

        channels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = self.channels.to_dict()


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
        if channels is not UNSET:
            field_dict["channels"] = channels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_body_advance_notice import UpdateListingSettingsBodyAdvanceNotice
        from ..models.update_listing_settings_body_booking_window import UpdateListingSettingsBodyBookingWindow
        from ..models.update_listing_settings_body_channels import UpdateListingSettingsBodyChannels
        from ..models.update_listing_settings_body_check_in import UpdateListingSettingsBodyCheckIn
        from ..models.update_listing_settings_body_check_out import UpdateListingSettingsBodyCheckOut
        from ..models.update_listing_settings_body_instant_book import UpdateListingSettingsBodyInstantBook
        from ..models.update_listing_settings_body_preparation_time import UpdateListingSettingsBodyPreparationTime
        from ..models.update_listing_settings_body_same_day_cutoff import UpdateListingSettingsBodySameDayCutoff
        d = dict(src_dict)
        _advance_notice = d.pop("advanceNotice", UNSET)
        advance_notice: UpdateListingSettingsBodyAdvanceNotice | Unset
        if isinstance(_advance_notice,  Unset):
            advance_notice = UNSET
        else:
            advance_notice = UpdateListingSettingsBodyAdvanceNotice.from_dict(_advance_notice)




        _booking_window = d.pop("bookingWindow", UNSET)
        booking_window: UpdateListingSettingsBodyBookingWindow | Unset
        if isinstance(_booking_window,  Unset):
            booking_window = UNSET
        else:
            booking_window = UpdateListingSettingsBodyBookingWindow.from_dict(_booking_window)




        _instant_book = d.pop("instantBook", UNSET)
        instant_book: UpdateListingSettingsBodyInstantBook | Unset
        if isinstance(_instant_book,  Unset):
            instant_book = UNSET
        else:
            instant_book = UpdateListingSettingsBodyInstantBook.from_dict(_instant_book)




        _preparation_time = d.pop("preparationTime", UNSET)
        preparation_time: UpdateListingSettingsBodyPreparationTime | Unset
        if isinstance(_preparation_time,  Unset):
            preparation_time = UNSET
        else:
            preparation_time = UpdateListingSettingsBodyPreparationTime.from_dict(_preparation_time)




        _check_in = d.pop("checkIn", UNSET)
        check_in: UpdateListingSettingsBodyCheckIn | Unset
        if isinstance(_check_in,  Unset):
            check_in = UNSET
        else:
            check_in = UpdateListingSettingsBodyCheckIn.from_dict(_check_in)




        _check_out = d.pop("checkOut", UNSET)
        check_out: UpdateListingSettingsBodyCheckOut | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = UpdateListingSettingsBodyCheckOut.from_dict(_check_out)




        _same_day_cutoff = d.pop("sameDayCutoff", UNSET)
        same_day_cutoff: UpdateListingSettingsBodySameDayCutoff | Unset
        if isinstance(_same_day_cutoff,  Unset):
            same_day_cutoff = UNSET
        else:
            same_day_cutoff = UpdateListingSettingsBodySameDayCutoff.from_dict(_same_day_cutoff)




        _channels = d.pop("channels", UNSET)
        channels: UpdateListingSettingsBodyChannels | Unset
        if isinstance(_channels,  Unset):
            channels = UNSET
        else:
            channels = UpdateListingSettingsBodyChannels.from_dict(_channels)




        update_listing_settings_body = cls(
            advance_notice=advance_notice,
            booking_window=booking_window,
            instant_book=instant_book,
            preparation_time=preparation_time,
            check_in=check_in,
            check_out=check_out,
            same_day_cutoff=same_day_cutoff,
            channels=channels,
        )

        return update_listing_settings_body

