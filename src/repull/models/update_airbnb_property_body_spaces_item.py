from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_property_body_spaces_item_photos_item import UpdateAirbnbPropertyBodySpacesItemPhotosItem





T = TypeVar("T", bound="UpdateAirbnbPropertyBodySpacesItem")



@_attrs_define
class UpdateAirbnbPropertyBodySpacesItem:
    """ 
        Attributes:
            type_ (str):
            space_id (str | Unset):
            name (None | str | Unset):
            photos (list[UpdateAirbnbPropertyBodySpacesItemPhotosItem] | Unset):
     """

    type_: str
    space_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    photos: list[UpdateAirbnbPropertyBodySpacesItemPhotosItem] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_property_body_spaces_item_photos_item import UpdateAirbnbPropertyBodySpacesItemPhotosItem
        type_ = self.type_

        space_id = self.space_id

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

        field_dict.update({
            "type": type_,
        })
        if space_id is not UNSET:
            field_dict["spaceId"] = space_id
        if name is not UNSET:
            field_dict["name"] = name
        if photos is not UNSET:
            field_dict["photos"] = photos

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_property_body_spaces_item_photos_item import UpdateAirbnbPropertyBodySpacesItemPhotosItem
        d = dict(src_dict)
        type_ = d.pop("type")

        space_id = d.pop("spaceId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _photos = d.pop("photos", UNSET)
        photos: list[UpdateAirbnbPropertyBodySpacesItemPhotosItem] | Unset = UNSET
        if _photos is not UNSET:
            photos = []
            for photos_item_data in _photos:
                photos_item = UpdateAirbnbPropertyBodySpacesItemPhotosItem.from_dict(photos_item_data)



                photos.append(photos_item)


        update_airbnb_property_body_spaces_item = cls(
            type_=type_,
            space_id=space_id,
            name=name,
            photos=photos,
        )

        return update_airbnb_property_body_spaces_item

