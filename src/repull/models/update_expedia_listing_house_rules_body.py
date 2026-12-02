from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_house_rules_body_age_and_groups_item import UpdateExpediaListingHouseRulesBodyAgeAndGroupsItem
  from ..models.update_expedia_listing_house_rules_body_other_policies_item import UpdateExpediaListingHouseRulesBodyOtherPoliciesItem





T = TypeVar("T", bound="UpdateExpediaListingHouseRulesBody")



@_attrs_define
class UpdateExpediaListingHouseRulesBody:
    """ 
        Attributes:
            other_policies (list[UpdateExpediaListingHouseRulesBodyOtherPoliciesItem] | Unset):
            age_and_groups (list[UpdateExpediaListingHouseRulesBodyAgeAndGroupsItem] | Unset):
     """

    other_policies: list[UpdateExpediaListingHouseRulesBodyOtherPoliciesItem] | Unset = UNSET
    age_and_groups: list[UpdateExpediaListingHouseRulesBodyAgeAndGroupsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_house_rules_body_age_and_groups_item import UpdateExpediaListingHouseRulesBodyAgeAndGroupsItem
        from ..models.update_expedia_listing_house_rules_body_other_policies_item import UpdateExpediaListingHouseRulesBodyOtherPoliciesItem
        other_policies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.other_policies, Unset):
            other_policies = []
            for other_policies_item_data in self.other_policies:
                other_policies_item = other_policies_item_data.to_dict()
                other_policies.append(other_policies_item)



        age_and_groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.age_and_groups, Unset):
            age_and_groups = []
            for age_and_groups_item_data in self.age_and_groups:
                age_and_groups_item = age_and_groups_item_data.to_dict()
                age_and_groups.append(age_and_groups_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if other_policies is not UNSET:
            field_dict["otherPolicies"] = other_policies
        if age_and_groups is not UNSET:
            field_dict["ageAndGroups"] = age_and_groups

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_house_rules_body_age_and_groups_item import UpdateExpediaListingHouseRulesBodyAgeAndGroupsItem
        from ..models.update_expedia_listing_house_rules_body_other_policies_item import UpdateExpediaListingHouseRulesBodyOtherPoliciesItem
        d = dict(src_dict)
        _other_policies = d.pop("otherPolicies", UNSET)
        other_policies: list[UpdateExpediaListingHouseRulesBodyOtherPoliciesItem] | Unset = UNSET
        if _other_policies is not UNSET:
            other_policies = []
            for other_policies_item_data in _other_policies:
                other_policies_item = UpdateExpediaListingHouseRulesBodyOtherPoliciesItem.from_dict(other_policies_item_data)



                other_policies.append(other_policies_item)


        _age_and_groups = d.pop("ageAndGroups", UNSET)
        age_and_groups: list[UpdateExpediaListingHouseRulesBodyAgeAndGroupsItem] | Unset = UNSET
        if _age_and_groups is not UNSET:
            age_and_groups = []
            for age_and_groups_item_data in _age_and_groups:
                age_and_groups_item = UpdateExpediaListingHouseRulesBodyAgeAndGroupsItem.from_dict(age_and_groups_item_data)



                age_and_groups.append(age_and_groups_item)


        update_expedia_listing_house_rules_body = cls(
            other_policies=other_policies,
            age_and_groups=age_and_groups,
        )


        update_expedia_listing_house_rules_body.additional_properties = d
        return update_expedia_listing_house_rules_body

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
