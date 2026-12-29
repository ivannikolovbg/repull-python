from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_pricing_body_type import UpdateListingPricingBodyType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_pricing_body_assignments_item import UpdateListingPricingBodyAssignmentsItem
  from ..models.update_listing_pricing_body_removals_item import UpdateListingPricingBodyRemovalsItem





T = TypeVar("T", bound="UpdateListingPricingBody")



@_attrs_define
class UpdateListingPricingBody:
    """ 
        Example:
            {'type': 'seasonal_rules', 'assignments': [{'ruleGroupId': '1234567', 'startDate': '2027-01-04', 'endDate':
                '2027-01-10'}]}

        Attributes:
            type_ (UpdateListingPricingBodyType):
            assignments (list[UpdateListingPricingBodyAssignmentsItem] | Unset):
            removals (list[UpdateListingPricingBodyRemovalsItem] | Unset):
     """

    type_: UpdateListingPricingBodyType
    assignments: list[UpdateListingPricingBodyAssignmentsItem] | Unset = UNSET
    removals: list[UpdateListingPricingBodyRemovalsItem] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_pricing_body_assignments_item import UpdateListingPricingBodyAssignmentsItem
        from ..models.update_listing_pricing_body_removals_item import UpdateListingPricingBodyRemovalsItem
        type_ = self.type_.value

        assignments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assignments, Unset):
            assignments = []
            for assignments_item_data in self.assignments:
                assignments_item = assignments_item_data.to_dict()
                assignments.append(assignments_item)



        removals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.removals, Unset):
            removals = []
            for removals_item_data in self.removals:
                removals_item = removals_item_data.to_dict()
                removals.append(removals_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "type": type_,
        })
        if assignments is not UNSET:
            field_dict["assignments"] = assignments
        if removals is not UNSET:
            field_dict["removals"] = removals

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_pricing_body_assignments_item import UpdateListingPricingBodyAssignmentsItem
        from ..models.update_listing_pricing_body_removals_item import UpdateListingPricingBodyRemovalsItem
        d = dict(src_dict)
        type_ = UpdateListingPricingBodyType(d.pop("type"))




        _assignments = d.pop("assignments", UNSET)
        assignments: list[UpdateListingPricingBodyAssignmentsItem] | Unset = UNSET
        if _assignments is not UNSET:
            assignments = []
            for assignments_item_data in _assignments:
                assignments_item = UpdateListingPricingBodyAssignmentsItem.from_dict(assignments_item_data)



                assignments.append(assignments_item)


        _removals = d.pop("removals", UNSET)
        removals: list[UpdateListingPricingBodyRemovalsItem] | Unset = UNSET
        if _removals is not UNSET:
            removals = []
            for removals_item_data in _removals:
                removals_item = UpdateListingPricingBodyRemovalsItem.from_dict(removals_item_data)



                removals.append(removals_item)


        update_listing_pricing_body = cls(
            type_=type_,
            assignments=assignments,
            removals=removals,
        )

        return update_listing_pricing_body

