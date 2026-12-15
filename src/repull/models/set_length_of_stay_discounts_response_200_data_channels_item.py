from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_length_of_stay_discounts_response_200_data_channels_item_channel import SetLengthOfStayDiscountsResponse200DataChannelsItemChannel
from ..models.set_length_of_stay_discounts_response_200_data_channels_item_supported_min_nights_type_0 import SetLengthOfStayDiscountsResponse200DataChannelsItemSupportedMinNightsType0
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetLengthOfStayDiscountsResponse200DataChannelsItem")



@_attrs_define
class SetLengthOfStayDiscountsResponse200DataChannelsItem:
    """ 
        Attributes:
            channel (SetLengthOfStayDiscountsResponse200DataChannelsItemChannel | Unset):
            connected (bool | Unset):
            supported_min_nights (list[int] | SetLengthOfStayDiscountsResponse200DataChannelsItemSupportedMinNightsType0 |
                Unset): `any`, or the only tiers the channel has (Vrbo: 7 and 28).
            max_min_nights (int | Unset): Booking.com: the longest tier it takes (30).
     """

    channel: SetLengthOfStayDiscountsResponse200DataChannelsItemChannel | Unset = UNSET
    connected: bool | Unset = UNSET
    supported_min_nights: list[int] | SetLengthOfStayDiscountsResponse200DataChannelsItemSupportedMinNightsType0 | Unset = UNSET
    max_min_nights: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        connected = self.connected

        supported_min_nights: list[int] | str | Unset
        if isinstance(self.supported_min_nights, Unset):
            supported_min_nights = UNSET
        elif isinstance(self.supported_min_nights, SetLengthOfStayDiscountsResponse200DataChannelsItemSupportedMinNightsType0):
            supported_min_nights = self.supported_min_nights.value
        else:
            supported_min_nights = self.supported_min_nights




        max_min_nights = self.max_min_nights


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if connected is not UNSET:
            field_dict["connected"] = connected
        if supported_min_nights is not UNSET:
            field_dict["supportedMinNights"] = supported_min_nights
        if max_min_nights is not UNSET:
            field_dict["maxMinNights"] = max_min_nights

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: SetLengthOfStayDiscountsResponse200DataChannelsItemChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = SetLengthOfStayDiscountsResponse200DataChannelsItemChannel(_channel)




        connected = d.pop("connected", UNSET)

        def _parse_supported_min_nights(data: object) -> list[int] | SetLengthOfStayDiscountsResponse200DataChannelsItemSupportedMinNightsType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                supported_min_nights_type_0 = SetLengthOfStayDiscountsResponse200DataChannelsItemSupportedMinNightsType0(data)



                return supported_min_nights_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            supported_min_nights_type_1 = cast(list[int], data)

            return supported_min_nights_type_1

        supported_min_nights = _parse_supported_min_nights(d.pop("supportedMinNights", UNSET))


        max_min_nights = d.pop("maxMinNights", UNSET)

        set_length_of_stay_discounts_response_200_data_channels_item = cls(
            channel=channel,
            connected=connected,
            supported_min_nights=supported_min_nights,
            max_min_nights=max_min_nights,
        )


        set_length_of_stay_discounts_response_200_data_channels_item.additional_properties = d
        return set_length_of_stay_discounts_response_200_data_channels_item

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
