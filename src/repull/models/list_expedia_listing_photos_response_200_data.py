from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_expedia_listing_photos_response_200_data_labels_item import ListExpediaListingPhotosResponse200DataLabelsItem
  from ..models.list_expedia_listing_photos_response_200_data_photos_item import ListExpediaListingPhotosResponse200DataPhotosItem
  from ..models.list_expedia_listing_photos_response_200_data_rooms_item import ListExpediaListingPhotosResponse200DataRoomsItem





T = TypeVar("T", bound="ListExpediaListingPhotosResponse200Data")



@_attrs_define
class ListExpediaListingPhotosResponse200Data:
    """ 
        Attributes:
            photos (list[ListExpediaListingPhotosResponse200DataPhotosItem] | Unset):
            rooms (list[ListExpediaListingPhotosResponse200DataRoomsItem] | Unset):
            labels (list[ListExpediaListingPhotosResponse200DataLabelsItem] | Unset):
     """

    photos: list[ListExpediaListingPhotosResponse200DataPhotosItem] | Unset = UNSET
    rooms: list[ListExpediaListingPhotosResponse200DataRoomsItem] | Unset = UNSET
    labels: list[ListExpediaListingPhotosResponse200DataLabelsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_expedia_listing_photos_response_200_data_labels_item import ListExpediaListingPhotosResponse200DataLabelsItem
        from ..models.list_expedia_listing_photos_response_200_data_photos_item import ListExpediaListingPhotosResponse200DataPhotosItem
        from ..models.list_expedia_listing_photos_response_200_data_rooms_item import ListExpediaListingPhotosResponse200DataRoomsItem
        photos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = []
            for photos_item_data in self.photos:
                photos_item = photos_item_data.to_dict()
                photos.append(photos_item)



        rooms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rooms, Unset):
            rooms = []
            for rooms_item_data in self.rooms:
                rooms_item = rooms_item_data.to_dict()
                rooms.append(rooms_item)



        labels: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = []
            for labels_item_data in self.labels:
                labels_item = labels_item_data.to_dict()
                labels.append(labels_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if photos is not UNSET:
            field_dict["photos"] = photos
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if labels is not UNSET:
            field_dict["labels"] = labels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_expedia_listing_photos_response_200_data_labels_item import ListExpediaListingPhotosResponse200DataLabelsItem
        from ..models.list_expedia_listing_photos_response_200_data_photos_item import ListExpediaListingPhotosResponse200DataPhotosItem
        from ..models.list_expedia_listing_photos_response_200_data_rooms_item import ListExpediaListingPhotosResponse200DataRoomsItem
        d = dict(src_dict)
        _photos = d.pop("photos", UNSET)
        photos: list[ListExpediaListingPhotosResponse200DataPhotosItem] | Unset = UNSET
        if _photos is not UNSET:
            photos = []
            for photos_item_data in _photos:
                photos_item = ListExpediaListingPhotosResponse200DataPhotosItem.from_dict(photos_item_data)



                photos.append(photos_item)


        _rooms = d.pop("rooms", UNSET)
        rooms: list[ListExpediaListingPhotosResponse200DataRoomsItem] | Unset = UNSET
        if _rooms is not UNSET:
            rooms = []
            for rooms_item_data in _rooms:
                rooms_item = ListExpediaListingPhotosResponse200DataRoomsItem.from_dict(rooms_item_data)



                rooms.append(rooms_item)


        _labels = d.pop("labels", UNSET)
        labels: list[ListExpediaListingPhotosResponse200DataLabelsItem] | Unset = UNSET
        if _labels is not UNSET:
            labels = []
            for labels_item_data in _labels:
                labels_item = ListExpediaListingPhotosResponse200DataLabelsItem.from_dict(labels_item_data)



                labels.append(labels_item)


        list_expedia_listing_photos_response_200_data = cls(
            photos=photos,
            rooms=rooms,
            labels=labels,
        )


        list_expedia_listing_photos_response_200_data.additional_properties = d
        return list_expedia_listing_photos_response_200_data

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
