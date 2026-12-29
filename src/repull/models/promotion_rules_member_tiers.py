from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PromotionRulesMemberTiers")



@_attrs_define
class PromotionRulesMemberTiers:
    """ Expedia member-only deal (`type: deal`, `audience: subscribers`): the discount per Expedia Group member tier, whole
    percents. Blue 10–73 (also `discount.percent`), Silver 11–74, Gold + Platinum 12–75; each tier higher than the one
    below. Send Blue alone (or `discountPercent`) for one discount for every member. `null` for a tier the deal does not
    set.

        Attributes:
            blue (int):
            silver (int | None | Unset):
            gold (int | None | Unset): Gold and Platinum members.
     """

    blue: int
    silver: int | None | Unset = UNSET
    gold: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        blue = self.blue

        silver: int | None | Unset
        if isinstance(self.silver, Unset):
            silver = UNSET
        else:
            silver = self.silver

        gold: int | None | Unset
        if isinstance(self.gold, Unset):
            gold = UNSET
        else:
            gold = self.gold


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "blue": blue,
        })
        if silver is not UNSET:
            field_dict["silver"] = silver
        if gold is not UNSET:
            field_dict["gold"] = gold

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        blue = d.pop("blue")

        def _parse_silver(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        silver = _parse_silver(d.pop("silver", UNSET))


        def _parse_gold(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gold = _parse_gold(d.pop("gold", UNSET))


        promotion_rules_member_tiers = cls(
            blue=blue,
            silver=silver,
            gold=gold,
        )


        promotion_rules_member_tiers.additional_properties = d
        return promotion_rules_member_tiers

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
