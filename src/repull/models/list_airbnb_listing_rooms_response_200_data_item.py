from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.list_airbnb_listing_rooms_response_200_data_item_beds_item import ListAirbnbListingRoomsResponse200DataItemBedsItem
  from ..models.list_airbnb_listing_rooms_response_200_data_item_room_amenities_type_0_item import ListAirbnbListingRoomsResponse200DataItemRoomAmenitiesType0Item





T = TypeVar("T", bound="ListAirbnbListingRoomsResponse200DataItem")



@_attrs_define
class ListAirbnbListingRoomsResponse200DataItem:
    """ 
        Attributes:
            id (str): Repull's id for the stored room.
            listing_airbnb_id (str): Repull's id for the Airbnb connection of the listing.
            room_id (str): Airbnb's room id — the `?roomId=` of PUT and DELETE. Example: 500123456.
            room_type (str): Airbnb's room type, e.g. `bedroom`, `full_bathroom`, `half_bathroom`, `exterior`. Example:
                full_bathroom.
            room_number (int | None): The room's position among the listing's rooms of the same type, from 1, in Airbnb's
                order — what Airbnb shows as "Bedroom 2". Airbnb does not return the number a room was created with, so this is
                worked out from Airbnb's order on every read. Example: 2.
            is_private (bool | None):
            room_amenities (list[ListAirbnbListingRoomsResponse200DataItemRoomAmenitiesType0Item] | None): The room's
                fixtures as last written through `POST`/`PUT …/rooms` (`room_amenities`). Airbnb accepts them on a write but
                does not return them when rooms are read, so Repull keeps what it wrote, and a sync does not erase it. `null`
                when no fixtures were written through Repull.
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            room_accessibility_features (list[Any] | None): The room's accessibility features, exactly as Airbnb returns
                them on its rooms read. `[]` when the room has none; `null` until the listing is next synced after this field
                shipped (Dec 2026).
            beds (list[ListAirbnbListingRoomsResponse200DataItemBedsItem]):
     """

    id: str
    listing_airbnb_id: str
    room_id: str
    room_type: str
    room_number: int | None
    is_private: bool | None
    room_amenities: list[ListAirbnbListingRoomsResponse200DataItemRoomAmenitiesType0Item] | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    room_accessibility_features: list[Any] | None
    beds: list[ListAirbnbListingRoomsResponse200DataItemBedsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_airbnb_listing_rooms_response_200_data_item_beds_item import ListAirbnbListingRoomsResponse200DataItemBedsItem
        from ..models.list_airbnb_listing_rooms_response_200_data_item_room_amenities_type_0_item import ListAirbnbListingRoomsResponse200DataItemRoomAmenitiesType0Item
        id = self.id

        listing_airbnb_id = self.listing_airbnb_id

        room_id = self.room_id

        room_type = self.room_type

        room_number: int | None
        room_number = self.room_number

        is_private: bool | None
        is_private = self.is_private

        room_amenities: list[dict[str, Any]] | None
        if isinstance(self.room_amenities, list):
            room_amenities = []
            for room_amenities_type_0_item_data in self.room_amenities:
                room_amenities_type_0_item = room_amenities_type_0_item_data.to_dict()
                room_amenities.append(room_amenities_type_0_item)


        else:
            room_amenities = self.room_amenities

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        room_accessibility_features: list[Any] | None
        if isinstance(self.room_accessibility_features, list):
            room_accessibility_features = self.room_accessibility_features


        else:
            room_accessibility_features = self.room_accessibility_features

        beds = []
        for beds_item_data in self.beds:
            beds_item = beds_item_data.to_dict()
            beds.append(beds_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "listingAirbnbId": listing_airbnb_id,
            "roomId": room_id,
            "roomType": room_type,
            "roomNumber": room_number,
            "isPrivate": is_private,
            "roomAmenities": room_amenities,
            "createdAt": created_at,
            "updatedAt": updated_at,
            "roomAccessibilityFeatures": room_accessibility_features,
            "beds": beds,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_airbnb_listing_rooms_response_200_data_item_beds_item import ListAirbnbListingRoomsResponse200DataItemBedsItem
        from ..models.list_airbnb_listing_rooms_response_200_data_item_room_amenities_type_0_item import ListAirbnbListingRoomsResponse200DataItemRoomAmenitiesType0Item
        d = dict(src_dict)
        id = d.pop("id")

        listing_airbnb_id = d.pop("listingAirbnbId")

        room_id = d.pop("roomId")

        room_type = d.pop("roomType")

        def _parse_room_number(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        room_number = _parse_room_number(d.pop("roomNumber"))


        def _parse_is_private(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_private = _parse_is_private(d.pop("isPrivate"))


        def _parse_room_amenities(data: object) -> list[ListAirbnbListingRoomsResponse200DataItemRoomAmenitiesType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                room_amenities_type_0 = []
                _room_amenities_type_0 = data
                for room_amenities_type_0_item_data in (_room_amenities_type_0):
                    room_amenities_type_0_item = ListAirbnbListingRoomsResponse200DataItemRoomAmenitiesType0Item.from_dict(room_amenities_type_0_item_data)



                    room_amenities_type_0.append(room_amenities_type_0_item)

                return room_amenities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ListAirbnbListingRoomsResponse200DataItemRoomAmenitiesType0Item] | None, data)

        room_amenities = _parse_room_amenities(d.pop("roomAmenities"))


        created_at = isoparse(d.pop("createdAt"))




        updated_at = isoparse(d.pop("updatedAt"))




        def _parse_room_accessibility_features(data: object) -> list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                room_accessibility_features_type_0 = cast(list[Any], data)

                return room_accessibility_features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None, data)

        room_accessibility_features = _parse_room_accessibility_features(d.pop("roomAccessibilityFeatures"))


        beds = []
        _beds = d.pop("beds")
        for beds_item_data in (_beds):
            beds_item = ListAirbnbListingRoomsResponse200DataItemBedsItem.from_dict(beds_item_data)



            beds.append(beds_item)


        list_airbnb_listing_rooms_response_200_data_item = cls(
            id=id,
            listing_airbnb_id=listing_airbnb_id,
            room_id=room_id,
            room_type=room_type,
            room_number=room_number,
            is_private=is_private,
            room_amenities=room_amenities,
            created_at=created_at,
            updated_at=updated_at,
            room_accessibility_features=room_accessibility_features,
            beds=beds,
        )


        list_airbnb_listing_rooms_response_200_data_item.additional_properties = d
        return list_airbnb_listing_rooms_response_200_data_item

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
