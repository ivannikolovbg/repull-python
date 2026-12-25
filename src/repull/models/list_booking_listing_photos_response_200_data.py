from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_booking_listing_photos_response_200_data_gallery_type_0 import ListBookingListingPhotosResponse200DataGalleryType0
  from ..models.list_booking_listing_photos_response_200_data_photos_item import ListBookingListingPhotosResponse200DataPhotosItem
  from ..models.list_booking_listing_photos_response_200_data_room_gallery_type_0 import ListBookingListingPhotosResponse200DataRoomGalleryType0
  from ..models.list_booking_listing_photos_response_200_data_tags_type_0_item import ListBookingListingPhotosResponse200DataTagsType0Item
  from ..models.list_booking_listing_photos_response_200_data_unavailable_item import ListBookingListingPhotosResponse200DataUnavailableItem





T = TypeVar("T", bound="ListBookingListingPhotosResponse200Data")



@_attrs_define
class ListBookingListingPhotosResponse200Data:
    """ 
        Attributes:
            photos (list[ListBookingListingPhotosResponse200DataPhotosItem] | Unset):
            gallery (ListBookingListingPhotosResponse200DataGalleryType0 | None | Unset):
            room_gallery (ListBookingListingPhotosResponse200DataRoomGalleryType0 | None | Unset): The gallery of the room
                this listing is mapped to.
            tags (list[ListBookingListingPhotosResponse200DataTagsType0Item] | None | Unset): Booking.com's photo tags — the
                ids `tag_ids` takes.
            truncated (bool | Unset): Present only when Repull could not read every page of the photo list;
                `truncatedReason` says why.
            truncated_reason (str | Unset):
            unavailable (list[ListBookingListingPhotosResponse200DataUnavailableItem] | Unset): Present only when
                Booking.com did not answer for part of the read: that part is null and `reason` is Booking.com's.
     """

    photos: list[ListBookingListingPhotosResponse200DataPhotosItem] | Unset = UNSET
    gallery: ListBookingListingPhotosResponse200DataGalleryType0 | None | Unset = UNSET
    room_gallery: ListBookingListingPhotosResponse200DataRoomGalleryType0 | None | Unset = UNSET
    tags: list[ListBookingListingPhotosResponse200DataTagsType0Item] | None | Unset = UNSET
    truncated: bool | Unset = UNSET
    truncated_reason: str | Unset = UNSET
    unavailable: list[ListBookingListingPhotosResponse200DataUnavailableItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_booking_listing_photos_response_200_data_gallery_type_0 import ListBookingListingPhotosResponse200DataGalleryType0
        from ..models.list_booking_listing_photos_response_200_data_photos_item import ListBookingListingPhotosResponse200DataPhotosItem
        from ..models.list_booking_listing_photos_response_200_data_room_gallery_type_0 import ListBookingListingPhotosResponse200DataRoomGalleryType0
        from ..models.list_booking_listing_photos_response_200_data_tags_type_0_item import ListBookingListingPhotosResponse200DataTagsType0Item
        from ..models.list_booking_listing_photos_response_200_data_unavailable_item import ListBookingListingPhotosResponse200DataUnavailableItem
        photos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = []
            for photos_item_data in self.photos:
                photos_item = photos_item_data.to_dict()
                photos.append(photos_item)



        gallery: dict[str, Any] | None | Unset
        if isinstance(self.gallery, Unset):
            gallery = UNSET
        elif isinstance(self.gallery, ListBookingListingPhotosResponse200DataGalleryType0):
            gallery = self.gallery.to_dict()
        else:
            gallery = self.gallery

        room_gallery: dict[str, Any] | None | Unset
        if isinstance(self.room_gallery, Unset):
            room_gallery = UNSET
        elif isinstance(self.room_gallery, ListBookingListingPhotosResponse200DataRoomGalleryType0):
            room_gallery = self.room_gallery.to_dict()
        else:
            room_gallery = self.room_gallery

        tags: list[dict[str, Any]] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item = tags_type_0_item_data.to_dict()
                tags.append(tags_type_0_item)


        else:
            tags = self.tags

        truncated = self.truncated

        truncated_reason = self.truncated_reason

        unavailable: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unavailable, Unset):
            unavailable = []
            for unavailable_item_data in self.unavailable:
                unavailable_item = unavailable_item_data.to_dict()
                unavailable.append(unavailable_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if photos is not UNSET:
            field_dict["photos"] = photos
        if gallery is not UNSET:
            field_dict["gallery"] = gallery
        if room_gallery is not UNSET:
            field_dict["roomGallery"] = room_gallery
        if tags is not UNSET:
            field_dict["tags"] = tags
        if truncated is not UNSET:
            field_dict["truncated"] = truncated
        if truncated_reason is not UNSET:
            field_dict["truncatedReason"] = truncated_reason
        if unavailable is not UNSET:
            field_dict["unavailable"] = unavailable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_booking_listing_photos_response_200_data_gallery_type_0 import ListBookingListingPhotosResponse200DataGalleryType0
        from ..models.list_booking_listing_photos_response_200_data_photos_item import ListBookingListingPhotosResponse200DataPhotosItem
        from ..models.list_booking_listing_photos_response_200_data_room_gallery_type_0 import ListBookingListingPhotosResponse200DataRoomGalleryType0
        from ..models.list_booking_listing_photos_response_200_data_tags_type_0_item import ListBookingListingPhotosResponse200DataTagsType0Item
        from ..models.list_booking_listing_photos_response_200_data_unavailable_item import ListBookingListingPhotosResponse200DataUnavailableItem
        d = dict(src_dict)
        _photos = d.pop("photos", UNSET)
        photos: list[ListBookingListingPhotosResponse200DataPhotosItem] | Unset = UNSET
        if _photos is not UNSET:
            photos = []
            for photos_item_data in _photos:
                photos_item = ListBookingListingPhotosResponse200DataPhotosItem.from_dict(photos_item_data)



                photos.append(photos_item)


        def _parse_gallery(data: object) -> ListBookingListingPhotosResponse200DataGalleryType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gallery_type_0 = ListBookingListingPhotosResponse200DataGalleryType0.from_dict(data)



                return gallery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListBookingListingPhotosResponse200DataGalleryType0 | None | Unset, data)

        gallery = _parse_gallery(d.pop("gallery", UNSET))


        def _parse_room_gallery(data: object) -> ListBookingListingPhotosResponse200DataRoomGalleryType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                room_gallery_type_0 = ListBookingListingPhotosResponse200DataRoomGalleryType0.from_dict(data)



                return room_gallery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListBookingListingPhotosResponse200DataRoomGalleryType0 | None | Unset, data)

        room_gallery = _parse_room_gallery(d.pop("roomGallery", UNSET))


        def _parse_tags(data: object) -> list[ListBookingListingPhotosResponse200DataTagsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in (_tags_type_0):
                    tags_type_0_item = ListBookingListingPhotosResponse200DataTagsType0Item.from_dict(tags_type_0_item_data)



                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ListBookingListingPhotosResponse200DataTagsType0Item] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))


        truncated = d.pop("truncated", UNSET)

        truncated_reason = d.pop("truncatedReason", UNSET)

        _unavailable = d.pop("unavailable", UNSET)
        unavailable: list[ListBookingListingPhotosResponse200DataUnavailableItem] | Unset = UNSET
        if _unavailable is not UNSET:
            unavailable = []
            for unavailable_item_data in _unavailable:
                unavailable_item = ListBookingListingPhotosResponse200DataUnavailableItem.from_dict(unavailable_item_data)



                unavailable.append(unavailable_item)


        list_booking_listing_photos_response_200_data = cls(
            photos=photos,
            gallery=gallery,
            room_gallery=room_gallery,
            tags=tags,
            truncated=truncated,
            truncated_reason=truncated_reason,
            unavailable=unavailable,
        )


        list_booking_listing_photos_response_200_data.additional_properties = d
        return list_booking_listing_photos_response_200_data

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
