from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_expedia_listing_photos_response_200_data_photos_item_rooms_item import ListExpediaListingPhotosResponse200DataPhotosItemRoomsItem





T = TypeVar("T", bound="ListExpediaListingPhotosResponse200DataPhotosItem")



@_attrs_define
class ListExpediaListingPhotosResponse200DataPhotosItem:
    """ 
        Attributes:
            id (str | Unset):
            url (None | str | Unset):
            label (None | str | Unset):
            cover (bool | Unset):
            status (None | str | Unset):
            caption (None | str | Unset):
            rank (int | None | Unset):
            on_room_type (bool | Unset):
            rooms (list[ListExpediaListingPhotosResponse200DataPhotosItemRoomsItem] | Unset):
     """

    id: str | Unset = UNSET
    url: None | str | Unset = UNSET
    label: None | str | Unset = UNSET
    cover: bool | Unset = UNSET
    status: None | str | Unset = UNSET
    caption: None | str | Unset = UNSET
    rank: int | None | Unset = UNSET
    on_room_type: bool | Unset = UNSET
    rooms: list[ListExpediaListingPhotosResponse200DataPhotosItemRoomsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_expedia_listing_photos_response_200_data_photos_item_rooms_item import ListExpediaListingPhotosResponse200DataPhotosItemRoomsItem
        id = self.id

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        cover = self.cover

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        caption: None | str | Unset
        if isinstance(self.caption, Unset):
            caption = UNSET
        else:
            caption = self.caption

        rank: int | None | Unset
        if isinstance(self.rank, Unset):
            rank = UNSET
        else:
            rank = self.rank

        on_room_type = self.on_room_type

        rooms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rooms, Unset):
            rooms = []
            for rooms_item_data in self.rooms:
                rooms_item = rooms_item_data.to_dict()
                rooms.append(rooms_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if url is not UNSET:
            field_dict["url"] = url
        if label is not UNSET:
            field_dict["label"] = label
        if cover is not UNSET:
            field_dict["cover"] = cover
        if status is not UNSET:
            field_dict["status"] = status
        if caption is not UNSET:
            field_dict["caption"] = caption
        if rank is not UNSET:
            field_dict["rank"] = rank
        if on_room_type is not UNSET:
            field_dict["onRoomType"] = on_room_type
        if rooms is not UNSET:
            field_dict["rooms"] = rooms

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_expedia_listing_photos_response_200_data_photos_item_rooms_item import ListExpediaListingPhotosResponse200DataPhotosItemRoomsItem
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        cover = d.pop("cover", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_caption(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caption = _parse_caption(d.pop("caption", UNSET))


        def _parse_rank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rank = _parse_rank(d.pop("rank", UNSET))


        on_room_type = d.pop("onRoomType", UNSET)

        _rooms = d.pop("rooms", UNSET)
        rooms: list[ListExpediaListingPhotosResponse200DataPhotosItemRoomsItem] | Unset = UNSET
        if _rooms is not UNSET:
            rooms = []
            for rooms_item_data in _rooms:
                rooms_item = ListExpediaListingPhotosResponse200DataPhotosItemRoomsItem.from_dict(rooms_item_data)



                rooms.append(rooms_item)


        list_expedia_listing_photos_response_200_data_photos_item = cls(
            id=id,
            url=url,
            label=label,
            cover=cover,
            status=status,
            caption=caption,
            rank=rank,
            on_room_type=on_room_type,
            rooms=rooms,
        )


        list_expedia_listing_photos_response_200_data_photos_item.additional_properties = d
        return list_expedia_listing_photos_response_200_data_photos_item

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
