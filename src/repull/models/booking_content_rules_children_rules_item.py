from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BookingContentRulesChildrenRulesItem")



@_attrs_define
class BookingContentRulesChildrenRulesItem:
    """ 
        Attributes:
            bed (str | Unset): `existing_bed`, `crib` or `extra_bed`.
            from_age (int | None | Unset):
            to_age (int | None | Unset):
            price (None | str | Unset):
            price_type (None | str | Unset): e.g. `free`.
            price_mode (None | str | Unset): e.g. `per_night`.
     """

    bed: str | Unset = UNSET
    from_age: int | None | Unset = UNSET
    to_age: int | None | Unset = UNSET
    price: None | str | Unset = UNSET
    price_type: None | str | Unset = UNSET
    price_mode: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        bed = self.bed

        from_age: int | None | Unset
        if isinstance(self.from_age, Unset):
            from_age = UNSET
        else:
            from_age = self.from_age

        to_age: int | None | Unset
        if isinstance(self.to_age, Unset):
            to_age = UNSET
        else:
            to_age = self.to_age

        price: None | str | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        price_type: None | str | Unset
        if isinstance(self.price_type, Unset):
            price_type = UNSET
        else:
            price_type = self.price_type

        price_mode: None | str | Unset
        if isinstance(self.price_mode, Unset):
            price_mode = UNSET
        else:
            price_mode = self.price_mode


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if bed is not UNSET:
            field_dict["bed"] = bed
        if from_age is not UNSET:
            field_dict["fromAge"] = from_age
        if to_age is not UNSET:
            field_dict["toAge"] = to_age
        if price is not UNSET:
            field_dict["price"] = price
        if price_type is not UNSET:
            field_dict["priceType"] = price_type
        if price_mode is not UNSET:
            field_dict["priceMode"] = price_mode

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bed = d.pop("bed", UNSET)

        def _parse_from_age(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        from_age = _parse_from_age(d.pop("fromAge", UNSET))


        def _parse_to_age(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        to_age = _parse_to_age(d.pop("toAge", UNSET))


        def _parse_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price = _parse_price(d.pop("price", UNSET))


        def _parse_price_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_type = _parse_price_type(d.pop("priceType", UNSET))


        def _parse_price_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_mode = _parse_price_mode(d.pop("priceMode", UNSET))


        booking_content_rules_children_rules_item = cls(
            bed=bed,
            from_age=from_age,
            to_age=to_age,
            price=price,
            price_type=price_type,
            price_mode=price_mode,
        )


        booking_content_rules_children_rules_item.additional_properties = d
        return booking_content_rules_children_rules_item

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
