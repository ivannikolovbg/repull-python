from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_booking_listing_cover_photo_response_200_data_gallery_type_0 import SetBookingListingCoverPhotoResponse200DataGalleryType0





T = TypeVar("T", bound="SetBookingListingCoverPhotoResponse200Data")



@_attrs_define
class SetBookingListingCoverPhotoResponse200Data:
    """ 
        Attributes:
            cover_photo_id (str | Unset):
            changed (bool | Unset):
            gallery (None | SetBookingListingCoverPhotoResponse200DataGalleryType0 | Unset):
     """

    cover_photo_id: str | Unset = UNSET
    changed: bool | Unset = UNSET
    gallery: None | SetBookingListingCoverPhotoResponse200DataGalleryType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_booking_listing_cover_photo_response_200_data_gallery_type_0 import SetBookingListingCoverPhotoResponse200DataGalleryType0
        cover_photo_id = self.cover_photo_id

        changed = self.changed

        gallery: dict[str, Any] | None | Unset
        if isinstance(self.gallery, Unset):
            gallery = UNSET
        elif isinstance(self.gallery, SetBookingListingCoverPhotoResponse200DataGalleryType0):
            gallery = self.gallery.to_dict()
        else:
            gallery = self.gallery


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if cover_photo_id is not UNSET:
            field_dict["coverPhotoId"] = cover_photo_id
        if changed is not UNSET:
            field_dict["changed"] = changed
        if gallery is not UNSET:
            field_dict["gallery"] = gallery

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_booking_listing_cover_photo_response_200_data_gallery_type_0 import SetBookingListingCoverPhotoResponse200DataGalleryType0
        d = dict(src_dict)
        cover_photo_id = d.pop("coverPhotoId", UNSET)

        changed = d.pop("changed", UNSET)

        def _parse_gallery(data: object) -> None | SetBookingListingCoverPhotoResponse200DataGalleryType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gallery_type_0 = SetBookingListingCoverPhotoResponse200DataGalleryType0.from_dict(data)



                return gallery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetBookingListingCoverPhotoResponse200DataGalleryType0 | Unset, data)

        gallery = _parse_gallery(d.pop("gallery", UNSET))


        set_booking_listing_cover_photo_response_200_data = cls(
            cover_photo_id=cover_photo_id,
            changed=changed,
            gallery=gallery,
        )


        set_booking_listing_cover_photo_response_200_data.additional_properties = d
        return set_booking_listing_cover_photo_response_200_data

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
