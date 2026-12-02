from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_fees_body_amenities_item import UpdateExpediaListingFeesBodyAmenitiesItem
  from ..models.update_expedia_listing_fees_body_guest_fee import UpdateExpediaListingFeesBodyGuestFee





T = TypeVar("T", bound="UpdateExpediaListingFeesBody")



@_attrs_define
class UpdateExpediaListingFeesBody:
    """ 
        Attributes:
            module_id (str | Unset):
            amenities (list[UpdateExpediaListingFeesBodyAmenitiesItem] | Unset):
            guest_fee (UpdateExpediaListingFeesBodyGuestFee | Unset):
     """

    module_id: str | Unset = UNSET
    amenities: list[UpdateExpediaListingFeesBodyAmenitiesItem] | Unset = UNSET
    guest_fee: UpdateExpediaListingFeesBodyGuestFee | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_fees_body_amenities_item import UpdateExpediaListingFeesBodyAmenitiesItem
        from ..models.update_expedia_listing_fees_body_guest_fee import UpdateExpediaListingFeesBodyGuestFee
        module_id = self.module_id

        amenities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.amenities, Unset):
            amenities = []
            for amenities_item_data in self.amenities:
                amenities_item = amenities_item_data.to_dict()
                amenities.append(amenities_item)



        guest_fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.guest_fee, Unset):
            guest_fee = self.guest_fee.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if module_id is not UNSET:
            field_dict["moduleId"] = module_id
        if amenities is not UNSET:
            field_dict["amenities"] = amenities
        if guest_fee is not UNSET:
            field_dict["guestFee"] = guest_fee

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_fees_body_amenities_item import UpdateExpediaListingFeesBodyAmenitiesItem
        from ..models.update_expedia_listing_fees_body_guest_fee import UpdateExpediaListingFeesBodyGuestFee
        d = dict(src_dict)
        module_id = d.pop("moduleId", UNSET)

        _amenities = d.pop("amenities", UNSET)
        amenities: list[UpdateExpediaListingFeesBodyAmenitiesItem] | Unset = UNSET
        if _amenities is not UNSET:
            amenities = []
            for amenities_item_data in _amenities:
                amenities_item = UpdateExpediaListingFeesBodyAmenitiesItem.from_dict(amenities_item_data)



                amenities.append(amenities_item)


        _guest_fee = d.pop("guestFee", UNSET)
        guest_fee: UpdateExpediaListingFeesBodyGuestFee | Unset
        if isinstance(_guest_fee,  Unset):
            guest_fee = UNSET
        else:
            guest_fee = UpdateExpediaListingFeesBodyGuestFee.from_dict(_guest_fee)




        update_expedia_listing_fees_body = cls(
            module_id=module_id,
            amenities=amenities,
            guest_fee=guest_fee,
        )


        update_expedia_listing_fees_body.additional_properties = d
        return update_expedia_listing_fees_body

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
