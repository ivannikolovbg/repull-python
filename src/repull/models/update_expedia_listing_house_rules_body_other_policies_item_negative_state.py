from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateExpediaListingHouseRulesBodyOtherPoliciesItemNegativeState")



@_attrs_define
class UpdateExpediaListingHouseRulesBodyOtherPoliciesItemNegativeState:
    """ With `exist: false`: `{exist: false}` clears the answer (unanswered) instead of answering "no".

        Attributes:
            exist (bool | Unset):
     """

    exist: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        exist = self.exist


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if exist is not UNSET:
            field_dict["exist"] = exist

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exist = d.pop("exist", UNSET)

        update_expedia_listing_house_rules_body_other_policies_item_negative_state = cls(
            exist=exist,
        )


        update_expedia_listing_house_rules_body_other_policies_item_negative_state.additional_properties = d
        return update_expedia_listing_house_rules_body_other_policies_item_negative_state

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
