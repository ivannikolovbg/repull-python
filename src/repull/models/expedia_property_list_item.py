from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.expedia_property_calendar_access import ExpediaPropertyCalendarAccess
  from ..models.expedia_property_list_item_room_types_item import ExpediaPropertyListItemRoomTypesItem





T = TypeVar("T", bound="ExpediaPropertyListItem")



@_attrs_define
class ExpediaPropertyListItem:
    """ 
        Attributes:
            units (int | None): Units Expedia sells of the property: the sum of its room types' units. `null` while any room
                type's count is unknown (no count from Partner Central and no listing mapped as its units). Example: 3.
            room_types (list[ExpediaPropertyListItemRoomTypesItem]): The property's room types and the units of each, as
                `GET /v1/channels/expedia/properties/{propertyId}` counts them. Empty until the property has been read from
                Partner Central.
            property_id (str | Unset):  Example: 139346196.
            connection_id (str | Unset):  Example: expedia:12.
            name (None | str | Unset):
            city (None | str | Unset):
            country (None | str | Unset):
            currency (None | str | Unset):
            business_model (None | str | Unset): Partner Central's payment model, e.g. `ExpediaCollect` or `HotelCollect`.
            status (None | str | Unset): `in_review` until Expedia approves a new property, then `active`.
            sync_enabled (bool | Unset):
            last_synced_at (datetime.datetime | None | Unset):
            calendar (ExpediaPropertyCalendarAccess | Unset): Whether another channel manager holds one Expedia property's
                Availability and Rates. Expedia reports it per property, so one property can sync with Repull while the
                account's other properties stay on another channel manager. Repull asks when the account connects and once a
                day. While `managedBy` is set, calendar sync is off for that property's units and turning it on returns `409
                calendar_managed_elsewhere`; bookings and messages keep working. A property Expedia has not answered for yet
                (`checkedAt: null`) shows its account's state.
     """

    units: int | None
    room_types: list[ExpediaPropertyListItemRoomTypesItem]
    property_id: str | Unset = UNSET
    connection_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET
    business_model: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    sync_enabled: bool | Unset = UNSET
    last_synced_at: datetime.datetime | None | Unset = UNSET
    calendar: ExpediaPropertyCalendarAccess | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.expedia_property_calendar_access import ExpediaPropertyCalendarAccess
        from ..models.expedia_property_list_item_room_types_item import ExpediaPropertyListItemRoomTypesItem
        units: int | None
        units = self.units

        room_types = []
        for room_types_item_data in self.room_types:
            room_types_item = room_types_item_data.to_dict()
            room_types.append(room_types_item)



        property_id = self.property_id

        connection_id = self.connection_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        business_model: None | str | Unset
        if isinstance(self.business_model, Unset):
            business_model = UNSET
        else:
            business_model = self.business_model

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        sync_enabled = self.sync_enabled

        last_synced_at: None | str | Unset
        if isinstance(self.last_synced_at, Unset):
            last_synced_at = UNSET
        elif isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        calendar: dict[str, Any] | Unset = UNSET
        if not isinstance(self.calendar, Unset):
            calendar = self.calendar.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "units": units,
            "roomTypes": room_types,
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if name is not UNSET:
            field_dict["name"] = name
        if city is not UNSET:
            field_dict["city"] = city
        if country is not UNSET:
            field_dict["country"] = country
        if currency is not UNSET:
            field_dict["currency"] = currency
        if business_model is not UNSET:
            field_dict["businessModel"] = business_model
        if status is not UNSET:
            field_dict["status"] = status
        if sync_enabled is not UNSET:
            field_dict["syncEnabled"] = sync_enabled
        if last_synced_at is not UNSET:
            field_dict["lastSyncedAt"] = last_synced_at
        if calendar is not UNSET:
            field_dict["calendar"] = calendar

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expedia_property_calendar_access import ExpediaPropertyCalendarAccess
        from ..models.expedia_property_list_item_room_types_item import ExpediaPropertyListItemRoomTypesItem
        d = dict(src_dict)
        def _parse_units(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        units = _parse_units(d.pop("units"))


        room_types = []
        _room_types = d.pop("roomTypes")
        for room_types_item_data in (_room_types):
            room_types_item = ExpediaPropertyListItemRoomTypesItem.from_dict(room_types_item_data)



            room_types.append(room_types_item)


        property_id = d.pop("propertyId", UNSET)

        connection_id = d.pop("connectionId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))


        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        def _parse_business_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        business_model = _parse_business_model(d.pop("businessModel", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        sync_enabled = d.pop("syncEnabled", UNSET)

        def _parse_last_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = isoparse(data)



                return last_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_synced_at = _parse_last_synced_at(d.pop("lastSyncedAt", UNSET))


        _calendar = d.pop("calendar", UNSET)
        calendar: ExpediaPropertyCalendarAccess | Unset
        if isinstance(_calendar,  Unset):
            calendar = UNSET
        else:
            calendar = ExpediaPropertyCalendarAccess.from_dict(_calendar)




        expedia_property_list_item = cls(
            units=units,
            room_types=room_types,
            property_id=property_id,
            connection_id=connection_id,
            name=name,
            city=city,
            country=country,
            currency=currency,
            business_model=business_model,
            status=status,
            sync_enabled=sync_enabled,
            last_synced_at=last_synced_at,
            calendar=calendar,
        )


        expedia_property_list_item.additional_properties = d
        return expedia_property_list_item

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
