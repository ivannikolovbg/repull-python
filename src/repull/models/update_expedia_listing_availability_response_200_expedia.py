from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateExpediaListingAvailabilityResponse200Expedia")



@_attrs_define
class UpdateExpediaListingAvailabilityResponse200Expedia:
    """ The Expedia room type this listing is a unit of.

        Attributes:
            listing_id (str | Unset):
            property_id (str | Unset):
            room_type_id (str | Unset):
            room_type_name (None | str | Unset):
            connection_id (None | str | Unset):
            currency (None | str | Unset):
            sync_enabled (bool | Unset): Rates & availability sync is on for the property: writes reach Expedia only when
                true.
            rate_source_listing_id (None | str | Unset): The unit whose price and stay rules the room type uses; null = the
                lowest price among the free units.
            unit_listing_ids (list[str] | Unset):
     """

    listing_id: str | Unset = UNSET
    property_id: str | Unset = UNSET
    room_type_id: str | Unset = UNSET
    room_type_name: None | str | Unset = UNSET
    connection_id: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET
    sync_enabled: bool | Unset = UNSET
    rate_source_listing_id: None | str | Unset = UNSET
    unit_listing_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        property_id = self.property_id

        room_type_id = self.room_type_id

        room_type_name: None | str | Unset
        if isinstance(self.room_type_name, Unset):
            room_type_name = UNSET
        else:
            room_type_name = self.room_type_name

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = self.connection_id

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        sync_enabled = self.sync_enabled

        rate_source_listing_id: None | str | Unset
        if isinstance(self.rate_source_listing_id, Unset):
            rate_source_listing_id = UNSET
        else:
            rate_source_listing_id = self.rate_source_listing_id

        unit_listing_ids: list[str] | Unset = UNSET
        if not isinstance(self.unit_listing_ids, Unset):
            unit_listing_ids = self.unit_listing_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if room_type_id is not UNSET:
            field_dict["roomTypeId"] = room_type_id
        if room_type_name is not UNSET:
            field_dict["roomTypeName"] = room_type_name
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if sync_enabled is not UNSET:
            field_dict["syncEnabled"] = sync_enabled
        if rate_source_listing_id is not UNSET:
            field_dict["rateSourceListingId"] = rate_source_listing_id
        if unit_listing_ids is not UNSET:
            field_dict["unitListingIds"] = unit_listing_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        property_id = d.pop("propertyId", UNSET)

        room_type_id = d.pop("roomTypeId", UNSET)

        def _parse_room_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        room_type_name = _parse_room_type_name(d.pop("roomTypeName", UNSET))


        def _parse_connection_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connection_id = _parse_connection_id(d.pop("connectionId", UNSET))


        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        sync_enabled = d.pop("syncEnabled", UNSET)

        def _parse_rate_source_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_source_listing_id = _parse_rate_source_listing_id(d.pop("rateSourceListingId", UNSET))


        unit_listing_ids = cast(list[str], d.pop("unitListingIds", UNSET))


        update_expedia_listing_availability_response_200_expedia = cls(
            listing_id=listing_id,
            property_id=property_id,
            room_type_id=room_type_id,
            room_type_name=room_type_name,
            connection_id=connection_id,
            currency=currency,
            sync_enabled=sync_enabled,
            rate_source_listing_id=rate_source_listing_id,
            unit_listing_ids=unit_listing_ids,
        )


        update_expedia_listing_availability_response_200_expedia.additional_properties = d
        return update_expedia_listing_availability_response_200_expedia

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
