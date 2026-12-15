from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_hotels_response_200_data_item_source import ListHotelsResponse200DataItemSource
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListHotelsResponse200DataItem")



@_attrs_define
class ListHotelsResponse200DataItem:
    """ 
        Attributes:
            id (str | Unset): A Repull hotel id, `booking:<hotelId>` for a Booking.com property, or `airbnb:<propertyId>`
                for an Airbnb property. Example: 30910.
            name (None | str | Unset):
            source (ListHotelsResponse200DataItemSource | Unset): `pms`: a hotel PMS (Cloudbeds, Mews) owns rooms and room
                counts. `booking`: a Booking.com property; room counts are the room count on Booking.com. `airbnb`: listings
                Airbnb grouped into one property (B&B and serviced apartments sharing a host and an address); the property's
                shared settings (check-in/out, house rules, Instant Book, cancellation, location) are the same for every room.
            provider (None | str | Unset):  Example: cloudbeds.
            city (None | str | Unset):
            room_type_count (int | Unset):
            unit_count (int | Unset): Rooms across all room types.
            status (None | str | Unset): Airbnb properties: `in_progress` (being set up, not visible to guests),
                `activated`, or `published` (a room is published). Null for PMS and Booking.com hotels. Example: published.
            host_id (None | str | Unset): Airbnb properties: the Airbnb account that owns it. Null otherwise. Example:
                22756813.
     """

    id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    source: ListHotelsResponse200DataItemSource | Unset = UNSET
    provider: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    room_type_count: int | Unset = UNSET
    unit_count: int | Unset = UNSET
    status: None | str | Unset = UNSET
    host_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value


        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        else:
            provider = self.provider

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        room_type_count = self.room_type_count

        unit_count = self.unit_count

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        host_id: None | str | Unset
        if isinstance(self.host_id, Unset):
            host_id = UNSET
        else:
            host_id = self.host_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if source is not UNSET:
            field_dict["source"] = source
        if provider is not UNSET:
            field_dict["provider"] = provider
        if city is not UNSET:
            field_dict["city"] = city
        if room_type_count is not UNSET:
            field_dict["roomTypeCount"] = room_type_count
        if unit_count is not UNSET:
            field_dict["unitCount"] = unit_count
        if status is not UNSET:
            field_dict["status"] = status
        if host_id is not UNSET:
            field_dict["hostId"] = host_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _source = d.pop("source", UNSET)
        source: ListHotelsResponse200DataItemSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = ListHotelsResponse200DataItemSource(_source)




        def _parse_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))


        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        room_type_count = d.pop("roomTypeCount", UNSET)

        unit_count = d.pop("unitCount", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_host_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        host_id = _parse_host_id(d.pop("hostId", UNSET))


        list_hotels_response_200_data_item = cls(
            id=id,
            name=name,
            source=source,
            provider=provider,
            city=city,
            room_type_count=room_type_count,
            unit_count=unit_count,
            status=status,
            host_id=host_id,
        )


        list_hotels_response_200_data_item.additional_properties = d
        return list_hotels_response_200_data_item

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
