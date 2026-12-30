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
  from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_advance_notice import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaAdvanceNotice
  from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_booking_window import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaBookingWindow
  from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_check_in import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckIn
  from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_check_out import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckOut
  from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_instant_book import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaInstantBook
  from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_preparation_time import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaPreparationTime
  from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_same_day_cutoff import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoff





T = TypeVar("T", bound="UpdateListingSettingsResponse200SettingsType0ChannelsExpedia")



@_attrs_define
class UpdateListingSettingsResponse200SettingsType0ChannelsExpedia:
    """ 
        Attributes:
            advance_notice (UpdateListingSettingsResponse200SettingsType0ChannelsExpediaAdvanceNotice | Unset):
            booking_window (UpdateListingSettingsResponse200SettingsType0ChannelsExpediaBookingWindow | Unset):
            instant_book (UpdateListingSettingsResponse200SettingsType0ChannelsExpediaInstantBook | Unset):
            preparation_time (UpdateListingSettingsResponse200SettingsType0ChannelsExpediaPreparationTime | Unset):
            check_in (UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckIn | Unset):
            check_out (UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckOut | Unset):
            same_day_cutoff (UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoff | Unset):
            last_pushed_at (datetime.datetime | None | Unset): Booking.com only: when the advance booking window last
                reached every Booking.com room of the listing.
            last_push_error (None | str | Unset): Booking.com only: why the last push did not reach every room, in
                Booking.com's words.
     """

    advance_notice: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaAdvanceNotice | Unset = UNSET
    booking_window: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaBookingWindow | Unset = UNSET
    instant_book: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaInstantBook | Unset = UNSET
    preparation_time: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaPreparationTime | Unset = UNSET
    check_in: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckIn | Unset = UNSET
    check_out: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckOut | Unset = UNSET
    same_day_cutoff: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoff | Unset = UNSET
    last_pushed_at: datetime.datetime | None | Unset = UNSET
    last_push_error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_advance_notice import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaAdvanceNotice
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_booking_window import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaBookingWindow
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_check_in import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckIn
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_check_out import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckOut
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_instant_book import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaInstantBook
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_preparation_time import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaPreparationTime
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_same_day_cutoff import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoff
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

        last_pushed_at: None | str | Unset
        if isinstance(self.last_pushed_at, Unset):
            last_pushed_at = UNSET
        elif isinstance(self.last_pushed_at, datetime.datetime):
            last_pushed_at = self.last_pushed_at.isoformat()
        else:
            last_pushed_at = self.last_pushed_at

        last_push_error: None | str | Unset
        if isinstance(self.last_push_error, Unset):
            last_push_error = UNSET
        else:
            last_push_error = self.last_push_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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
        if last_pushed_at is not UNSET:
            field_dict["lastPushedAt"] = last_pushed_at
        if last_push_error is not UNSET:
            field_dict["lastPushError"] = last_push_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_advance_notice import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaAdvanceNotice
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_booking_window import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaBookingWindow
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_check_in import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckIn
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_check_out import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckOut
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_instant_book import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaInstantBook
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_preparation_time import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaPreparationTime
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_same_day_cutoff import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoff
        d = dict(src_dict)
        _advance_notice = d.pop("advanceNotice", UNSET)
        advance_notice: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaAdvanceNotice | Unset
        if isinstance(_advance_notice,  Unset):
            advance_notice = UNSET
        else:
            advance_notice = UpdateListingSettingsResponse200SettingsType0ChannelsExpediaAdvanceNotice.from_dict(_advance_notice)




        _booking_window = d.pop("bookingWindow", UNSET)
        booking_window: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaBookingWindow | Unset
        if isinstance(_booking_window,  Unset):
            booking_window = UNSET
        else:
            booking_window = UpdateListingSettingsResponse200SettingsType0ChannelsExpediaBookingWindow.from_dict(_booking_window)




        _instant_book = d.pop("instantBook", UNSET)
        instant_book: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaInstantBook | Unset
        if isinstance(_instant_book,  Unset):
            instant_book = UNSET
        else:
            instant_book = UpdateListingSettingsResponse200SettingsType0ChannelsExpediaInstantBook.from_dict(_instant_book)




        _preparation_time = d.pop("preparationTime", UNSET)
        preparation_time: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaPreparationTime | Unset
        if isinstance(_preparation_time,  Unset):
            preparation_time = UNSET
        else:
            preparation_time = UpdateListingSettingsResponse200SettingsType0ChannelsExpediaPreparationTime.from_dict(_preparation_time)




        _check_in = d.pop("checkIn", UNSET)
        check_in: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckIn | Unset
        if isinstance(_check_in,  Unset):
            check_in = UNSET
        else:
            check_in = UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckIn.from_dict(_check_in)




        _check_out = d.pop("checkOut", UNSET)
        check_out: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckOut | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = UpdateListingSettingsResponse200SettingsType0ChannelsExpediaCheckOut.from_dict(_check_out)




        _same_day_cutoff = d.pop("sameDayCutoff", UNSET)
        same_day_cutoff: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoff | Unset
        if isinstance(_same_day_cutoff,  Unset):
            same_day_cutoff = UNSET
        else:
            same_day_cutoff = UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoff.from_dict(_same_day_cutoff)




        def _parse_last_pushed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_pushed_at_type_0 = isoparse(data)



                return last_pushed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_pushed_at = _parse_last_pushed_at(d.pop("lastPushedAt", UNSET))


        def _parse_last_push_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_push_error = _parse_last_push_error(d.pop("lastPushError", UNSET))


        update_listing_settings_response_200_settings_type_0_channels_expedia = cls(
            advance_notice=advance_notice,
            booking_window=booking_window,
            instant_book=instant_book,
            preparation_time=preparation_time,
            check_in=check_in,
            check_out=check_out,
            same_day_cutoff=same_day_cutoff,
            last_pushed_at=last_pushed_at,
            last_push_error=last_push_error,
        )


        update_listing_settings_response_200_settings_type_0_channels_expedia.additional_properties = d
        return update_listing_settings_response_200_settings_type_0_channels_expedia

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
