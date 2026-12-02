from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_expedia_listing_amenities_body_scope import UpdateExpediaListingAmenitiesBodyScope
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_amenities_body_amenities_item import UpdateExpediaListingAmenitiesBodyAmenitiesItem





T = TypeVar("T", bound="UpdateExpediaListingAmenitiesBody")



@_attrs_define
class UpdateExpediaListingAmenitiesBody:
    """ 
        Attributes:
            module_id (str):
            amenities (list[UpdateExpediaListingAmenitiesBodyAmenitiesItem]):
            scope (UpdateExpediaListingAmenitiesBodyScope | Unset):
     """

    module_id: str
    amenities: list[UpdateExpediaListingAmenitiesBodyAmenitiesItem]
    scope: UpdateExpediaListingAmenitiesBodyScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_amenities_body_amenities_item import UpdateExpediaListingAmenitiesBodyAmenitiesItem
        module_id = self.module_id

        amenities = []
        for amenities_item_data in self.amenities:
            amenities_item = amenities_item_data.to_dict()
            amenities.append(amenities_item)



        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "moduleId": module_id,
            "amenities": amenities,
        })
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_amenities_body_amenities_item import UpdateExpediaListingAmenitiesBodyAmenitiesItem
        d = dict(src_dict)
        module_id = d.pop("moduleId")

        amenities = []
        _amenities = d.pop("amenities")
        for amenities_item_data in (_amenities):
            amenities_item = UpdateExpediaListingAmenitiesBodyAmenitiesItem.from_dict(amenities_item_data)



            amenities.append(amenities_item)


        _scope = d.pop("scope", UNSET)
        scope: UpdateExpediaListingAmenitiesBodyScope | Unset
        if isinstance(_scope,  Unset):
            scope = UNSET
        else:
            scope = UpdateExpediaListingAmenitiesBodyScope(_scope)




        update_expedia_listing_amenities_body = cls(
            module_id=module_id,
            amenities=amenities,
            scope=scope,
        )


        update_expedia_listing_amenities_body.additional_properties = d
        return update_expedia_listing_amenities_body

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
