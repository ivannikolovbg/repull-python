from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_body_channels_airbnb import UpdateListingSettingsBodyChannelsAirbnb
  from ..models.update_listing_settings_body_channels_booking import UpdateListingSettingsBodyChannelsBooking
  from ..models.update_listing_settings_body_channels_expedia import UpdateListingSettingsBodyChannelsExpedia
  from ..models.update_listing_settings_body_channels_vrbo import UpdateListingSettingsBodyChannelsVrbo





T = TypeVar("T", bound="UpdateListingSettingsBodyChannels")



@_attrs_define
class UpdateListingSettingsBodyChannels:
    """ 
        Attributes:
            airbnb (UpdateListingSettingsBodyChannelsAirbnb | Unset): Settings for this channel only. They win over the top-
                level values for this channel. On Booking.com, `null` for `advanceNotice` or `bookingWindow` removes the
                Booking.com value, so Booking.com follows the listing again.
            booking (UpdateListingSettingsBodyChannelsBooking | Unset): Settings for this channel only. They win over the
                top-level values for this channel. On Booking.com, `null` for `advanceNotice` or `bookingWindow` removes the
                Booking.com value, so Booking.com follows the listing again.
            vrbo (UpdateListingSettingsBodyChannelsVrbo | Unset): Settings for this channel only. They win over the top-
                level values for this channel. On Booking.com, `null` for `advanceNotice` or `bookingWindow` removes the
                Booking.com value, so Booking.com follows the listing again.
            expedia (UpdateListingSettingsBodyChannelsExpedia | Unset): Settings for this channel only. They win over the
                top-level values for this channel. On Booking.com, `null` for `advanceNotice` or `bookingWindow` removes the
                Booking.com value, so Booking.com follows the listing again.
     """

    airbnb: UpdateListingSettingsBodyChannelsAirbnb | Unset = UNSET
    booking: UpdateListingSettingsBodyChannelsBooking | Unset = UNSET
    vrbo: UpdateListingSettingsBodyChannelsVrbo | Unset = UNSET
    expedia: UpdateListingSettingsBodyChannelsExpedia | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_body_channels_airbnb import UpdateListingSettingsBodyChannelsAirbnb
        from ..models.update_listing_settings_body_channels_booking import UpdateListingSettingsBodyChannelsBooking
        from ..models.update_listing_settings_body_channels_expedia import UpdateListingSettingsBodyChannelsExpedia
        from ..models.update_listing_settings_body_channels_vrbo import UpdateListingSettingsBodyChannelsVrbo
        airbnb: dict[str, Any] | Unset = UNSET
        if not isinstance(self.airbnb, Unset):
            airbnb = self.airbnb.to_dict()

        booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = self.booking.to_dict()

        vrbo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vrbo, Unset):
            vrbo = self.vrbo.to_dict()

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if airbnb is not UNSET:
            field_dict["airbnb"] = airbnb
        if booking is not UNSET:
            field_dict["booking"] = booking
        if vrbo is not UNSET:
            field_dict["vrbo"] = vrbo
        if expedia is not UNSET:
            field_dict["expedia"] = expedia

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_body_channels_airbnb import UpdateListingSettingsBodyChannelsAirbnb
        from ..models.update_listing_settings_body_channels_booking import UpdateListingSettingsBodyChannelsBooking
        from ..models.update_listing_settings_body_channels_expedia import UpdateListingSettingsBodyChannelsExpedia
        from ..models.update_listing_settings_body_channels_vrbo import UpdateListingSettingsBodyChannelsVrbo
        d = dict(src_dict)
        _airbnb = d.pop("airbnb", UNSET)
        airbnb: UpdateListingSettingsBodyChannelsAirbnb | Unset
        if isinstance(_airbnb,  Unset):
            airbnb = UNSET
        else:
            airbnb = UpdateListingSettingsBodyChannelsAirbnb.from_dict(_airbnb)




        _booking = d.pop("booking", UNSET)
        booking: UpdateListingSettingsBodyChannelsBooking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = UpdateListingSettingsBodyChannelsBooking.from_dict(_booking)




        _vrbo = d.pop("vrbo", UNSET)
        vrbo: UpdateListingSettingsBodyChannelsVrbo | Unset
        if isinstance(_vrbo,  Unset):
            vrbo = UNSET
        else:
            vrbo = UpdateListingSettingsBodyChannelsVrbo.from_dict(_vrbo)




        _expedia = d.pop("expedia", UNSET)
        expedia: UpdateListingSettingsBodyChannelsExpedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = UpdateListingSettingsBodyChannelsExpedia.from_dict(_expedia)




        update_listing_settings_body_channels = cls(
            airbnb=airbnb,
            booking=booking,
            vrbo=vrbo,
            expedia=expedia,
        )

        return update_listing_settings_body_channels

