from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_airbnb_property_response_200_spaces_item_photos_item import GetAirbnbPropertyResponse200SpacesItemPhotosItem





T = TypeVar("T", bound="GetAirbnbPropertyResponse200SpacesItem")



@_attrs_define
class GetAirbnbPropertyResponse200SpacesItem:
    """ 
        Attributes:
            space_id (None | str | Unset):
            type_ (None | str | Unset):  Example: POOL.
            name (None | str | Unset):
            photos (list[GetAirbnbPropertyResponse200SpacesItemPhotosItem] | Unset):
     """

    space_id: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    photos: list[GetAirbnbPropertyResponse200SpacesItemPhotosItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_airbnb_property_response_200_spaces_item_photos_item import GetAirbnbPropertyResponse200SpacesItemPhotosItem
        space_id: None | str | Unset
        if isinstance(self.space_id, Unset):
            space_id = UNSET
        else:
            space_id = self.space_id

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        photos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = []
            for photos_item_data in self.photos:
                photos_item = photos_item_data.to_dict()
                photos.append(photos_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if space_id is not UNSET:
            field_dict["spaceId"] = space_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if name is not UNSET:
            field_dict["name"] = name
        if photos is not UNSET:
            field_dict["photos"] = photos

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_airbnb_property_response_200_spaces_item_photos_item import GetAirbnbPropertyResponse200SpacesItemPhotosItem
        d = dict(src_dict)
        def _parse_space_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        space_id = _parse_space_id(d.pop("spaceId", UNSET))


        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _photos = d.pop("photos", UNSET)
        photos: list[GetAirbnbPropertyResponse200SpacesItemPhotosItem] | Unset = UNSET
        if _photos is not UNSET:
            photos = []
            for photos_item_data in _photos:
                photos_item = GetAirbnbPropertyResponse200SpacesItemPhotosItem.from_dict(photos_item_data)



                photos.append(photos_item)


        get_airbnb_property_response_200_spaces_item = cls(
            space_id=space_id,
            type_=type_,
            name=name,
            photos=photos,
        )


        get_airbnb_property_response_200_spaces_item.additional_properties = d
        return get_airbnb_property_response_200_spaces_item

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
