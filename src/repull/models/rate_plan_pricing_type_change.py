from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_pricing_type_change_from_type_1 import RatePlanPricingTypeChangeFromType1
from ..models.rate_plan_pricing_type_change_from_type_2_type_1 import RatePlanPricingTypeChangeFromType2Type1
from ..models.rate_plan_pricing_type_change_from_type_3_type_1 import RatePlanPricingTypeChangeFromType3Type1
from ..models.rate_plan_pricing_type_change_to import RatePlanPricingTypeChangeTo
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_pricing_type_change_rooms_item import RatePlanPricingTypeChangeRoomsItem





T = TypeVar("T", bound="RatePlanPricingTypeChange")



@_attrs_define
class RatePlanPricingTypeChange:
    """ Only on the answer to a PATCH that sent `pricingType`: what changed on each room. Booking.com removes a room-rate's
    prices when its pricing type changes, so `pricesRemoved: true` means the prices must be sent again.

        Attributes:
            from_ (None | RatePlanPricingTypeChangeFromType1 | RatePlanPricingTypeChangeFromType2Type1 |
                RatePlanPricingTypeChangeFromType3Type1 | Unset):
            to (RatePlanPricingTypeChangeTo | Unset):
            rooms (list[RatePlanPricingTypeChangeRoomsItem] | Unset):
            prices_removed (bool | Unset):
            next_step (None | str | Unset):  Example: Booking.com removed this rate plan's prices on the rooms that changed.
                Send the prices again: PUT /v1/availability/{propertyId} with the nights and prices, or change the calendar so
                Repull pushes it..
     """

    from_: None | RatePlanPricingTypeChangeFromType1 | RatePlanPricingTypeChangeFromType2Type1 | RatePlanPricingTypeChangeFromType3Type1 | Unset = UNSET
    to: RatePlanPricingTypeChangeTo | Unset = UNSET
    rooms: list[RatePlanPricingTypeChangeRoomsItem] | Unset = UNSET
    prices_removed: bool | Unset = UNSET
    next_step: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_pricing_type_change_rooms_item import RatePlanPricingTypeChangeRoomsItem
        from_: None | str | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        elif isinstance(self.from_, RatePlanPricingTypeChangeFromType1):
            from_ = self.from_.value
        elif isinstance(self.from_, RatePlanPricingTypeChangeFromType2Type1):
            from_ = self.from_.value
        elif isinstance(self.from_, RatePlanPricingTypeChangeFromType3Type1):
            from_ = self.from_.value
        else:
            from_ = self.from_

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.value


        rooms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rooms, Unset):
            rooms = []
            for rooms_item_data in self.rooms:
                rooms_item = rooms_item_data.to_dict()
                rooms.append(rooms_item)



        prices_removed = self.prices_removed

        next_step: None | str | Unset
        if isinstance(self.next_step, Unset):
            next_step = UNSET
        else:
            next_step = self.next_step


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if prices_removed is not UNSET:
            field_dict["pricesRemoved"] = prices_removed
        if next_step is not UNSET:
            field_dict["nextStep"] = next_step

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_pricing_type_change_rooms_item import RatePlanPricingTypeChangeRoomsItem
        d = dict(src_dict)
        def _parse_from_(data: object) -> None | RatePlanPricingTypeChangeFromType1 | RatePlanPricingTypeChangeFromType2Type1 | RatePlanPricingTypeChangeFromType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_type_1 = RatePlanPricingTypeChangeFromType1(data)



                return from_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_type_2_type_1 = RatePlanPricingTypeChangeFromType2Type1(data)



                return from_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_type_3_type_1 = RatePlanPricingTypeChangeFromType3Type1(data)



                return from_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RatePlanPricingTypeChangeFromType1 | RatePlanPricingTypeChangeFromType2Type1 | RatePlanPricingTypeChangeFromType3Type1 | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))


        _to = d.pop("to", UNSET)
        to: RatePlanPricingTypeChangeTo | Unset
        if isinstance(_to,  Unset):
            to = UNSET
        else:
            to = RatePlanPricingTypeChangeTo(_to)




        _rooms = d.pop("rooms", UNSET)
        rooms: list[RatePlanPricingTypeChangeRoomsItem] | Unset = UNSET
        if _rooms is not UNSET:
            rooms = []
            for rooms_item_data in _rooms:
                rooms_item = RatePlanPricingTypeChangeRoomsItem.from_dict(rooms_item_data)



                rooms.append(rooms_item)


        prices_removed = d.pop("pricesRemoved", UNSET)

        def _parse_next_step(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_step = _parse_next_step(d.pop("nextStep", UNSET))


        rate_plan_pricing_type_change = cls(
            from_=from_,
            to=to,
            rooms=rooms,
            prices_removed=prices_removed,
            next_step=next_step,
        )


        rate_plan_pricing_type_change.additional_properties = d
        return rate_plan_pricing_type_change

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
