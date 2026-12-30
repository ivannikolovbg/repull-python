from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_response_200_listing_updated_item import UpdateListingSettingsResponse200ListingUpdatedItem
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateListingSettingsResponse200Listing")



@_attrs_define
class UpdateListingSettingsResponse200Listing:
    """ 
        Attributes:
            updated (list[UpdateListingSettingsResponse200ListingUpdatedItem] | Unset): The listing's own values that
                changed. A `sameDayCutoff` that Airbnb or Booking.com took is listed as `advanceNotice`, the listing value it
                sets.
     """

    updated: list[UpdateListingSettingsResponse200ListingUpdatedItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        updated: list[str] | Unset = UNSET
        if not isinstance(self.updated, Unset):
            updated = []
            for updated_item_data in self.updated:
                updated_item = updated_item_data.value
                updated.append(updated_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if updated is not UNSET:
            field_dict["updated"] = updated

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _updated = d.pop("updated", UNSET)
        updated: list[UpdateListingSettingsResponse200ListingUpdatedItem] | Unset = UNSET
        if _updated is not UNSET:
            updated = []
            for updated_item_data in _updated:
                updated_item = UpdateListingSettingsResponse200ListingUpdatedItem(updated_item_data)



                updated.append(updated_item)


        update_listing_settings_response_200_listing = cls(
            updated=updated,
        )


        update_listing_settings_response_200_listing.additional_properties = d
        return update_listing_settings_response_200_listing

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
