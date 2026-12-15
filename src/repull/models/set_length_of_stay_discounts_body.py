from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_length_of_stay_discounts_body_channels_item import SetLengthOfStayDiscountsBodyChannelsItem
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_length_of_stay_discounts_body_discounts_item import SetLengthOfStayDiscountsBodyDiscountsItem





T = TypeVar("T", bound="SetLengthOfStayDiscountsBody")



@_attrs_define
class SetLengthOfStayDiscountsBody:
    """ 
        Attributes:
            discounts (list[SetLengthOfStayDiscountsBodyDiscountsItem]): At most 10 tiers, each `minNights` once. A longer
                stay can't get a smaller percent.
            channels (list[SetLengthOfStayDiscountsBodyChannelsItem] | Unset): Default: every channel the listing is
                connected to.
     """

    discounts: list[SetLengthOfStayDiscountsBodyDiscountsItem]
    channels: list[SetLengthOfStayDiscountsBodyChannelsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_length_of_stay_discounts_body_discounts_item import SetLengthOfStayDiscountsBodyDiscountsItem
        discounts = []
        for discounts_item_data in self.discounts:
            discounts_item = discounts_item_data.to_dict()
            discounts.append(discounts_item)



        channels: list[str] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item = channels_item_data.value
                channels.append(channels_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "discounts": discounts,
        })
        if channels is not UNSET:
            field_dict["channels"] = channels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_length_of_stay_discounts_body_discounts_item import SetLengthOfStayDiscountsBodyDiscountsItem
        d = dict(src_dict)
        discounts = []
        _discounts = d.pop("discounts")
        for discounts_item_data in (_discounts):
            discounts_item = SetLengthOfStayDiscountsBodyDiscountsItem.from_dict(discounts_item_data)



            discounts.append(discounts_item)


        _channels = d.pop("channels", UNSET)
        channels: list[SetLengthOfStayDiscountsBodyChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = SetLengthOfStayDiscountsBodyChannelsItem(channels_item_data)



                channels.append(channels_item)


        set_length_of_stay_discounts_body = cls(
            discounts=discounts,
            channels=channels,
        )


        set_length_of_stay_discounts_body.additional_properties = d
        return set_length_of_stay_discounts_body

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
