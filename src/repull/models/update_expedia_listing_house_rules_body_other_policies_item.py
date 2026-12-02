from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_house_rules_body_other_policies_item_negative_state import UpdateExpediaListingHouseRulesBodyOtherPoliciesItemNegativeState





T = TypeVar("T", bound="UpdateExpediaListingHouseRulesBodyOtherPoliciesItem")



@_attrs_define
class UpdateExpediaListingHouseRulesBodyOtherPoliciesItem:
    """ 
        Attributes:
            amenity_id (str):
            value (bool | float | None | str | Unset):
            exist (bool | Unset): `false` = Partner Central's "no" for this amenity.
            negative_state (UpdateExpediaListingHouseRulesBodyOtherPoliciesItemNegativeState | Unset): With `exist: false`:
                `{exist: false}` clears the answer (unanswered) instead of answering "no".
     """

    amenity_id: str
    value: bool | float | None | str | Unset = UNSET
    exist: bool | Unset = UNSET
    negative_state: UpdateExpediaListingHouseRulesBodyOtherPoliciesItemNegativeState | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_house_rules_body_other_policies_item_negative_state import UpdateExpediaListingHouseRulesBodyOtherPoliciesItemNegativeState
        amenity_id = self.amenity_id

        value: bool | float | None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        exist = self.exist

        negative_state: dict[str, Any] | Unset = UNSET
        if not isinstance(self.negative_state, Unset):
            negative_state = self.negative_state.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "amenityId": amenity_id,
        })
        if value is not UNSET:
            field_dict["value"] = value
        if exist is not UNSET:
            field_dict["exist"] = exist
        if negative_state is not UNSET:
            field_dict["negativeState"] = negative_state

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_house_rules_body_other_policies_item_negative_state import UpdateExpediaListingHouseRulesBodyOtherPoliciesItemNegativeState
        d = dict(src_dict)
        amenity_id = d.pop("amenityId")

        def _parse_value(data: object) -> bool | float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | float | None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))


        exist = d.pop("exist", UNSET)

        _negative_state = d.pop("negativeState", UNSET)
        negative_state: UpdateExpediaListingHouseRulesBodyOtherPoliciesItemNegativeState | Unset
        if isinstance(_negative_state,  Unset):
            negative_state = UNSET
        else:
            negative_state = UpdateExpediaListingHouseRulesBodyOtherPoliciesItemNegativeState.from_dict(_negative_state)




        update_expedia_listing_house_rules_body_other_policies_item = cls(
            amenity_id=amenity_id,
            value=value,
            exist=exist,
            negative_state=negative_state,
        )


        update_expedia_listing_house_rules_body_other_policies_item.additional_properties = d
        return update_expedia_listing_house_rules_body_other_policies_item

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
