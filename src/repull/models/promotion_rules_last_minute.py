from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.promotion_rules_last_minute_unit import PromotionRulesLastMinuteUnit
from ..types import UNSET, Unset






T = TypeVar("T", bound="PromotionRulesLastMinute")



@_attrs_define
class PromotionRulesLastMinute:
    """ Bookings made at most `value` days or hours before arrival. Expedia: `{"unit": "day", "value": 1–30}` is its last-
    minute deal, `{"unit": "hour", "value": 24}` its same-day deal.

        Attributes:
            unit (PromotionRulesLastMinuteUnit | Unset):
            value (int | Unset):
     """

    unit: PromotionRulesLastMinuteUnit | Unset = UNSET
    value: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit.value


        value = self.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if unit is not UNSET:
            field_dict["unit"] = unit
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _unit = d.pop("unit", UNSET)
        unit: PromotionRulesLastMinuteUnit | Unset
        if isinstance(_unit,  Unset):
            unit = UNSET
        else:
            unit = PromotionRulesLastMinuteUnit(_unit)




        value = d.pop("value", UNSET)

        promotion_rules_last_minute = cls(
            unit=unit,
            value=value,
        )


        promotion_rules_last_minute.additional_properties = d
        return promotion_rules_last_minute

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
