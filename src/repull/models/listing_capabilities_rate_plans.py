from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_capabilities_rate_plans_channels_item import ListingCapabilitiesRatePlansChannelsItem
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListingCapabilitiesRatePlans")



@_attrs_define
class ListingCapabilitiesRatePlans:
    """ Rate plans (`/v1/listings/{id}/rate-plans`): the channels of this listing that have them. Airbnb and Vrbo have none.

        Attributes:
            channels (list[ListingCapabilitiesRatePlansChannelsItem] | Unset):
            create (bool | Unset): Plans can be created for this listing (it is on Booking.com or Expedia).
     """

    channels: list[ListingCapabilitiesRatePlansChannelsItem] | Unset = UNSET
    create: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channels: list[str] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item = channels_item_data.value
                channels.append(channels_item)



        create = self.create


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channels is not UNSET:
            field_dict["channels"] = channels
        if create is not UNSET:
            field_dict["create"] = create

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _channels = d.pop("channels", UNSET)
        channels: list[ListingCapabilitiesRatePlansChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = ListingCapabilitiesRatePlansChannelsItem(channels_item_data)



                channels.append(channels_item)


        create = d.pop("create", UNSET)

        listing_capabilities_rate_plans = cls(
            channels=channels,
            create=create,
        )


        listing_capabilities_rate_plans.additional_properties = d
        return listing_capabilities_rate_plans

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
