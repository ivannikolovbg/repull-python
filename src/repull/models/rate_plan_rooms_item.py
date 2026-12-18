from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_rooms_item_pricing_type_type_1 import RatePlanRoomsItemPricingTypeType1
from ..models.rate_plan_rooms_item_pricing_type_type_2_type_1 import RatePlanRoomsItemPricingTypeType2Type1
from ..models.rate_plan_rooms_item_pricing_type_type_3_type_1 import RatePlanRoomsItemPricingTypeType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RatePlanRoomsItem")



@_attrs_define
class RatePlanRoomsItem:
    """ 
        Attributes:
            listing_id (None | str | Unset):
            room_id (str | Unset):
            sellable (bool | Unset): The channel sells this plan on this room now.
            pricing_type (None | RatePlanRoomsItemPricingTypeType1 | RatePlanRoomsItemPricingTypeType2Type1 |
                RatePlanRoomsItemPricingTypeType3Type1 | Unset): Booking.com: how this room-rate is priced — `standard` (one
                price), `rlo` (one price with occupancy offsets), `obp` (a price per occupancy), `los` (a price per length of
                stay). Null when the plan is not sold on the room.
     """

    listing_id: None | str | Unset = UNSET
    room_id: str | Unset = UNSET
    sellable: bool | Unset = UNSET
    pricing_type: None | RatePlanRoomsItemPricingTypeType1 | RatePlanRoomsItemPricingTypeType2Type1 | RatePlanRoomsItemPricingTypeType3Type1 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id: None | str | Unset
        if isinstance(self.listing_id, Unset):
            listing_id = UNSET
        else:
            listing_id = self.listing_id

        room_id = self.room_id

        sellable = self.sellable

        pricing_type: None | str | Unset
        if isinstance(self.pricing_type, Unset):
            pricing_type = UNSET
        elif isinstance(self.pricing_type, RatePlanRoomsItemPricingTypeType1):
            pricing_type = self.pricing_type.value
        elif isinstance(self.pricing_type, RatePlanRoomsItemPricingTypeType2Type1):
            pricing_type = self.pricing_type.value
        elif isinstance(self.pricing_type, RatePlanRoomsItemPricingTypeType3Type1):
            pricing_type = self.pricing_type.value
        else:
            pricing_type = self.pricing_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if sellable is not UNSET:
            field_dict["sellable"] = sellable
        if pricing_type is not UNSET:
            field_dict["pricingType"] = pricing_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_id = _parse_listing_id(d.pop("listingId", UNSET))


        room_id = d.pop("roomId", UNSET)

        sellable = d.pop("sellable", UNSET)

        def _parse_pricing_type(data: object) -> None | RatePlanRoomsItemPricingTypeType1 | RatePlanRoomsItemPricingTypeType2Type1 | RatePlanRoomsItemPricingTypeType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_type_type_1 = RatePlanRoomsItemPricingTypeType1(data)



                return pricing_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_type_type_2_type_1 = RatePlanRoomsItemPricingTypeType2Type1(data)



                return pricing_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_type_type_3_type_1 = RatePlanRoomsItemPricingTypeType3Type1(data)



                return pricing_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RatePlanRoomsItemPricingTypeType1 | RatePlanRoomsItemPricingTypeType2Type1 | RatePlanRoomsItemPricingTypeType3Type1 | Unset, data)

        pricing_type = _parse_pricing_type(d.pop("pricingType", UNSET))


        rate_plan_rooms_item = cls(
            listing_id=listing_id,
            room_id=room_id,
            sellable=sellable,
            pricing_type=pricing_type,
        )


        rate_plan_rooms_item.additional_properties = d
        return rate_plan_rooms_item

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
