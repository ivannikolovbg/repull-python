from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_listing_photo_response_200_results_room_gallery import UpdateBookingListingPhotoResponse200ResultsRoomGallery
  from ..models.update_booking_listing_photo_response_200_results_tag_ids import UpdateBookingListingPhotoResponse200ResultsTagIds





T = TypeVar("T", bound="UpdateBookingListingPhotoResponse200Results")



@_attrs_define
class UpdateBookingListingPhotoResponse200Results:
    """ 
        Attributes:
            tag_ids (UpdateBookingListingPhotoResponse200ResultsTagIds | Unset):
            room_gallery (UpdateBookingListingPhotoResponse200ResultsRoomGallery | Unset):
     """

    tag_ids: UpdateBookingListingPhotoResponse200ResultsTagIds | Unset = UNSET
    room_gallery: UpdateBookingListingPhotoResponse200ResultsRoomGallery | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_listing_photo_response_200_results_room_gallery import UpdateBookingListingPhotoResponse200ResultsRoomGallery
        from ..models.update_booking_listing_photo_response_200_results_tag_ids import UpdateBookingListingPhotoResponse200ResultsTagIds
        tag_ids: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tag_ids, Unset):
            tag_ids = self.tag_ids.to_dict()

        room_gallery: dict[str, Any] | Unset = UNSET
        if not isinstance(self.room_gallery, Unset):
            room_gallery = self.room_gallery.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if tag_ids is not UNSET:
            field_dict["tagIds"] = tag_ids
        if room_gallery is not UNSET:
            field_dict["roomGallery"] = room_gallery

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_listing_photo_response_200_results_room_gallery import UpdateBookingListingPhotoResponse200ResultsRoomGallery
        from ..models.update_booking_listing_photo_response_200_results_tag_ids import UpdateBookingListingPhotoResponse200ResultsTagIds
        d = dict(src_dict)
        _tag_ids = d.pop("tagIds", UNSET)
        tag_ids: UpdateBookingListingPhotoResponse200ResultsTagIds | Unset
        if isinstance(_tag_ids,  Unset):
            tag_ids = UNSET
        else:
            tag_ids = UpdateBookingListingPhotoResponse200ResultsTagIds.from_dict(_tag_ids)




        _room_gallery = d.pop("roomGallery", UNSET)
        room_gallery: UpdateBookingListingPhotoResponse200ResultsRoomGallery | Unset
        if isinstance(_room_gallery,  Unset):
            room_gallery = UNSET
        else:
            room_gallery = UpdateBookingListingPhotoResponse200ResultsRoomGallery.from_dict(_room_gallery)




        update_booking_listing_photo_response_200_results = cls(
            tag_ids=tag_ids,
            room_gallery=room_gallery,
        )


        update_booking_listing_photo_response_200_results.additional_properties = d
        return update_booking_listing_photo_response_200_results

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
