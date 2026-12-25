from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_airbnb import GetListingQualityResponse200ChannelsAirbnb
  from ..models.get_listing_quality_response_200_channels_booking import GetListingQualityResponse200ChannelsBooking
  from ..models.get_listing_quality_response_200_channels_expedia import GetListingQualityResponse200ChannelsExpedia





T = TypeVar("T", bound="GetListingQualityResponse200Channels")



@_attrs_define
class GetListingQualityResponse200Channels:
    """ One entry per connected channel.

        Attributes:
            airbnb (GetListingQualityResponse200ChannelsAirbnb | Unset): Airbnb: the answer of `GET
                /v1/channels/airbnb/listings/{id}/quality` (quality standards, reservation issues and monthly quality stats,
                from Repull's copy). With `type=stats|all` it carries `host`, the host account's monthly quality stats (`source`
                says whether they are Airbnb's own numbers or summed from the host's listings in your workspace).
            booking (GetListingQualityResponse200ChannelsBooking | Unset): Booking.com: the answer of `GET
                /v1/channels/booking/listings/{id}/quality`.
            expedia (GetListingQualityResponse200ChannelsExpedia | Unset): Expedia: the answer of `GET
                /v1/channels/expedia/listings/{id}/quality` — Partner Central's content score, next steps and subscores.
     """

    airbnb: GetListingQualityResponse200ChannelsAirbnb | Unset = UNSET
    booking: GetListingQualityResponse200ChannelsBooking | Unset = UNSET
    expedia: GetListingQualityResponse200ChannelsExpedia | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_airbnb import GetListingQualityResponse200ChannelsAirbnb
        from ..models.get_listing_quality_response_200_channels_booking import GetListingQualityResponse200ChannelsBooking
        from ..models.get_listing_quality_response_200_channels_expedia import GetListingQualityResponse200ChannelsExpedia
        airbnb: dict[str, Any] | Unset = UNSET
        if not isinstance(self.airbnb, Unset):
            airbnb = self.airbnb.to_dict()

        booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = self.booking.to_dict()

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if airbnb is not UNSET:
            field_dict["airbnb"] = airbnb
        if booking is not UNSET:
            field_dict["booking"] = booking
        if expedia is not UNSET:
            field_dict["expedia"] = expedia

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_airbnb import GetListingQualityResponse200ChannelsAirbnb
        from ..models.get_listing_quality_response_200_channels_booking import GetListingQualityResponse200ChannelsBooking
        from ..models.get_listing_quality_response_200_channels_expedia import GetListingQualityResponse200ChannelsExpedia
        d = dict(src_dict)
        _airbnb = d.pop("airbnb", UNSET)
        airbnb: GetListingQualityResponse200ChannelsAirbnb | Unset
        if isinstance(_airbnb,  Unset):
            airbnb = UNSET
        else:
            airbnb = GetListingQualityResponse200ChannelsAirbnb.from_dict(_airbnb)




        _booking = d.pop("booking", UNSET)
        booking: GetListingQualityResponse200ChannelsBooking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = GetListingQualityResponse200ChannelsBooking.from_dict(_booking)




        _expedia = d.pop("expedia", UNSET)
        expedia: GetListingQualityResponse200ChannelsExpedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = GetListingQualityResponse200ChannelsExpedia.from_dict(_expedia)




        get_listing_quality_response_200_channels = cls(
            airbnb=airbnb,
            booking=booking,
            expedia=expedia,
        )


        get_listing_quality_response_200_channels.additional_properties = d
        return get_listing_quality_response_200_channels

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
