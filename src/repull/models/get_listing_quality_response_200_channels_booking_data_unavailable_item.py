from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_quality_response_200_channels_booking_data_unavailable_item_part import GetListingQualityResponse200ChannelsBookingDataUnavailableItemPart
from ..types import UNSET, Unset






T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingDataUnavailableItem")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingDataUnavailableItem:
    """ 
        Attributes:
            part (GetListingQualityResponse200ChannelsBookingDataUnavailableItemPart | Unset):
            code (str | Unset):
            reason (str | Unset):
            booking_ruid (str | Unset):
     """

    part: GetListingQualityResponse200ChannelsBookingDataUnavailableItemPart | Unset = UNSET
    code: str | Unset = UNSET
    reason: str | Unset = UNSET
    booking_ruid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        part: str | Unset = UNSET
        if not isinstance(self.part, Unset):
            part = self.part.value


        code = self.code

        reason = self.reason

        booking_ruid = self.booking_ruid


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if part is not UNSET:
            field_dict["part"] = part
        if code is not UNSET:
            field_dict["code"] = code
        if reason is not UNSET:
            field_dict["reason"] = reason
        if booking_ruid is not UNSET:
            field_dict["bookingRuid"] = booking_ruid

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _part = d.pop("part", UNSET)
        part: GetListingQualityResponse200ChannelsBookingDataUnavailableItemPart | Unset
        if isinstance(_part,  Unset):
            part = UNSET
        else:
            part = GetListingQualityResponse200ChannelsBookingDataUnavailableItemPart(_part)




        code = d.pop("code", UNSET)

        reason = d.pop("reason", UNSET)

        booking_ruid = d.pop("bookingRuid", UNSET)

        get_listing_quality_response_200_channels_booking_data_unavailable_item = cls(
            part=part,
            code=code,
            reason=reason,
            booking_ruid=booking_ruid,
        )


        get_listing_quality_response_200_channels_booking_data_unavailable_item.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data_unavailable_item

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
