from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_content_rules_children_rules_item import BookingContentRulesChildrenRulesItem





T = TypeVar("T", bound="BookingContentRulesChildren")



@_attrs_define
class BookingContentRulesChildren:
    """ 
        Attributes:
            allowed (bool | None | Unset):
            min_age (int | None | Unset):
            cribs (bool | None | Unset):
            extra_beds (bool | None | Unset):
            rules (list[BookingContentRulesChildrenRulesItem] | Unset): Per-age prices for children in existing beds, cribs
                and extra beds.
     """

    allowed: bool | None | Unset = UNSET
    min_age: int | None | Unset = UNSET
    cribs: bool | None | Unset = UNSET
    extra_beds: bool | None | Unset = UNSET
    rules: list[BookingContentRulesChildrenRulesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_content_rules_children_rules_item import BookingContentRulesChildrenRulesItem
        allowed: bool | None | Unset
        if isinstance(self.allowed, Unset):
            allowed = UNSET
        else:
            allowed = self.allowed

        min_age: int | None | Unset
        if isinstance(self.min_age, Unset):
            min_age = UNSET
        else:
            min_age = self.min_age

        cribs: bool | None | Unset
        if isinstance(self.cribs, Unset):
            cribs = UNSET
        else:
            cribs = self.cribs

        extra_beds: bool | None | Unset
        if isinstance(self.extra_beds, Unset):
            extra_beds = UNSET
        else:
            extra_beds = self.extra_beds

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if min_age is not UNSET:
            field_dict["minAge"] = min_age
        if cribs is not UNSET:
            field_dict["cribs"] = cribs
        if extra_beds is not UNSET:
            field_dict["extraBeds"] = extra_beds
        if rules is not UNSET:
            field_dict["rules"] = rules

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_content_rules_children_rules_item import BookingContentRulesChildrenRulesItem
        d = dict(src_dict)
        def _parse_allowed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allowed = _parse_allowed(d.pop("allowed", UNSET))


        def _parse_min_age(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_age = _parse_min_age(d.pop("minAge", UNSET))


        def _parse_cribs(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        cribs = _parse_cribs(d.pop("cribs", UNSET))


        def _parse_extra_beds(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        extra_beds = _parse_extra_beds(d.pop("extraBeds", UNSET))


        _rules = d.pop("rules", UNSET)
        rules: list[BookingContentRulesChildrenRulesItem] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = BookingContentRulesChildrenRulesItem.from_dict(rules_item_data)



                rules.append(rules_item)


        booking_content_rules_children = cls(
            allowed=allowed,
            min_age=min_age,
            cribs=cribs,
            extra_beds=extra_beds,
            rules=rules,
        )


        booking_content_rules_children.additional_properties = d
        return booking_content_rules_children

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
