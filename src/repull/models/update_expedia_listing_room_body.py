from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_room_body_spaces_item import UpdateExpediaListingRoomBodySpacesItem





T = TypeVar("T", bound="UpdateExpediaListingRoomBody")



@_attrs_define
class UpdateExpediaListingRoomBody:
    """ 
        Attributes:
            max_occupancy (int | Unset):
            adult_occupancy (int | Unset):
            child_occupancy (int | Unset):
            smoking_policy (str | Unset):
            spaces (list[UpdateExpediaListingRoomBodySpacesItem] | Unset):
            name (list[str] | Unset):
     """

    max_occupancy: int | Unset = UNSET
    adult_occupancy: int | Unset = UNSET
    child_occupancy: int | Unset = UNSET
    smoking_policy: str | Unset = UNSET
    spaces: list[UpdateExpediaListingRoomBodySpacesItem] | Unset = UNSET
    name: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_room_body_spaces_item import UpdateExpediaListingRoomBodySpacesItem
        max_occupancy = self.max_occupancy

        adult_occupancy = self.adult_occupancy

        child_occupancy = self.child_occupancy

        smoking_policy = self.smoking_policy

        spaces: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.spaces, Unset):
            spaces = []
            for spaces_item_data in self.spaces:
                spaces_item = spaces_item_data.to_dict()
                spaces.append(spaces_item)



        name: list[str] | Unset = UNSET
        if not isinstance(self.name, Unset):
            name = self.name




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if max_occupancy is not UNSET:
            field_dict["maxOccupancy"] = max_occupancy
        if adult_occupancy is not UNSET:
            field_dict["adultOccupancy"] = adult_occupancy
        if child_occupancy is not UNSET:
            field_dict["childOccupancy"] = child_occupancy
        if smoking_policy is not UNSET:
            field_dict["smokingPolicy"] = smoking_policy
        if spaces is not UNSET:
            field_dict["spaces"] = spaces
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_room_body_spaces_item import UpdateExpediaListingRoomBodySpacesItem
        d = dict(src_dict)
        max_occupancy = d.pop("maxOccupancy", UNSET)

        adult_occupancy = d.pop("adultOccupancy", UNSET)

        child_occupancy = d.pop("childOccupancy", UNSET)

        smoking_policy = d.pop("smokingPolicy", UNSET)

        _spaces = d.pop("spaces", UNSET)
        spaces: list[UpdateExpediaListingRoomBodySpacesItem] | Unset = UNSET
        if _spaces is not UNSET:
            spaces = []
            for spaces_item_data in _spaces:
                spaces_item = UpdateExpediaListingRoomBodySpacesItem.from_dict(spaces_item_data)



                spaces.append(spaces_item)


        name = cast(list[str], d.pop("name", UNSET))


        update_expedia_listing_room_body = cls(
            max_occupancy=max_occupancy,
            adult_occupancy=adult_occupancy,
            child_occupancy=child_occupancy,
            smoking_policy=smoking_policy,
            spaces=spaces,
            name=name,
        )


        update_expedia_listing_room_body.additional_properties = d
        return update_expedia_listing_room_body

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
